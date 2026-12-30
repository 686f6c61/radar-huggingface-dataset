# azampatti/NemoChonk-Flash-422B-K5-Adapter

## Resumen

NemoChonk-Flash-422B K=5 Adapter es un adaptador de curación (healing adapter) en BF16 para modelos MoE, publicado por el usuario azampatti, que permite ejecutar el checkpoint `Mia-AiLab/NemoChonk-Flash-422B-A24B-Preview-FITQ2-3.5bpw` con enrutamiento de tronco `K=5` (la mitad del valor por defecto, `K=10`), sin modificar los pesos base del modelo. El adaptador corrige la degradación de calidad que provoca el recorte del número de expertos activos: se entrenó mediante autodestilación KL pura de 6,0 millones de tokens desde el profesor sin recortar (`K=10`).

Técnicamente no es un modelo completo, sino un conjunto de 252 tensores BF16 repartidos por las 36 capas MoE del modelo base, con un tamaño de 293 MB y un sobrecoste de 193,5 MiB de VRAM por rango en TP=2. Cada capa MoE añade un MLP residual de experto compartido con activación SiLU (`r_se=256`, repartido 128 por rango en TP=2), un residual latente de bajo rango (`r_lat=96`) y una escala RMSNorm específica para la rama enrutada.

Su relevancia actual es práctica: según los datos del autor, con el adaptador se recupera la paridad de calidad con `K=10` (82,4 % frente a 81,0 % en NeoBenchmark de 70 tareas, diferencia dentro del ruido bootstrap) manteniendo un 24,5 % más de velocidad de decodificación y reduciendo un 11,6 % la hinchazón de tokens respecto a `K=5` sin curar. Requiere aplicar un parche al motor `NemoChonk-Engine` y dispone de licencia e idiomas no declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador sobre modelo MoE (transformer con enrutamiento por expertos); el adaptador añade MLP residual de experto compartido + residual latente de bajo rango por capa MoE |
| Parametros totales | No disponible para el adaptador; el modelo base se denomina 422B (parametros no confirmados en la informacion proporcionada) |
| Parametros activos | No confirmado; el identificador del modelo base indica `A24B` como indicio de 24B activos (no confirmado en la informacion proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador se distribuye en BF16; el modelo base es un checkpoint cuantizado `FITQ2-3.5bpw` |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | `adapter.safetensors` (252 tensores BF16, 293 MB) + parche `nemochonk-engine-k5-adapter.patch` |

## Arquitectura y entrenamiento

El modelo base es un MoE de 36 capas MoE que, por defecto, enruta `K=10` expertos en el tronco y mantiene un borrador especulativo MTP con `k_mtp=10`. El adaptador reduce únicamente el enrutamiento del tronco a `K=5` y añade por capa MoE tres componentes con metadatos `format=nemochonk_k5_adapter_v2`, `dtype=bfloat16`, `k_trunk=5`, `r_se=256`, `r_lat=96`, `se_act=silu`: un MLP residual de experto compartido con activación SiLU (repartido entre tensores paralelos: 128 por rango en TP=2), un residual latente de bajo rango de dimensión 96 y una escala RMSNorm por capa para la rama enrutada.

El entrenamiento consistió en autodestilación KL pura sobre los top-128 del mecanismo *Lumped-Tail*, con 6,0 millones de tokens, tomando como profesor el modelo sin recortar (`K=10`) y como estudiante el modelo con `K=5`. No se modifican los pesos base en ningún momento. El parche asociado al motor (10 archivos, +371/−75 líneas) añade los overrides `NC_TRUNK_TOP_K` y `NC_ROUTED_SCALE`, un cargador de safetensors `--adapter`/`NC_ADAPTER_PATH` con despacho `act=silu` (y compatibilidad con `clamped_relu2`), el reenvío de variables de entorno en `scripts/tp4_cluster.sh` y una comprobación de seguridad en `fuse_shared_a8` durante la decodificación cuando hay adaptador activo.

## Capacidades

- Permite ejecutar el modelo base en modo `K=5` con calidad de salida equivalente a `K=10`, según los resultados declarados por el autor.
- No aporta capacidades nuevas por sí mismo: hereda las del modelo base (generación de texto y cualquier capacidad de razonamiento, código o matemáticas que tenga el checkpoint base), no detalladas en la información proporcionada.
- Mantiene intacto el borrador especulativo MTP del modelo base en `k_mtp=10`, de modo que la decodificación especulativa sigue operativa.
- Reducción del coste de cómputo por paso al activar la mitad de expertos en el tronco, con un aumento del 24,5 % en velocidad de decodificación en la configuración medida.
- Soporte de tool calling, function calling, agentes, capacidades multilingües o vision: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue de inferencia de alto rendimiento en clústeres TP=2/TP=4: el adaptador permite bajar el enrutamiento de tronco a `K=5` y obtener alrededor de 40,7 tok/s de generación y 79,7 tok/s de pared en N=2, frente a 32,7 y 63,8 tok/s con `K=10`, manteniendo la calidad.
- Reducción del coste por token servido: el ahorro de cómputo de enrutamiento (mitad de expertos activos en el tronco) se traduce directamente en menor tiempo de GPU por petición sin degradar la evaluación.
- Evaluación comparativa de técnicas de poda y curación de MoE: el adaptador sirve como caso reproducible para medir el efecto de un adaptador de bajo rango más experto compartido sobre un recorte de enrutamiento.
- Investigación en destilación de conocimiento entre variantes del mismo modelo: el flujo de autodestilación KL con profesor `K=10` y estudiante `K=5` es replicable con el parche y el adaptador publicados.
- Servicio de asistencia y generación de texto largo en producción: al heredar el modelo base y conservar la paridad de calidad, puede sustituir a la configuración `K=10` en cargas de conversación multi-turno, siempre que el modelo base cumpla los requisitos de contexto e idioma (no especificados).
- Integración en pipelines de decodificación especulativa: al mantener `k_mtp=10` mientras el tronco va a `K=5`, encaja en servidores que combinan borrador MTP y verificación, con menor coste por paso verificado.
- Experimento de reducción de tokens: el adaptador recorta la hinchazón de tokens frente a `K=5` sin curar un 11,6 % (426.279 frente a 482.112 tokens en el benchmark), útil para abaratar generaciones largas.

## Benchmarks y rendimiento

Datos declarados por el autor (Dual-Spark GB10, TP=2, NeoBenchmark de 70 tareas):

| Configuración | Puntuación | Velocidad Gen / Pared @ N=2 | Tokens totales | Tiempo de pared |
|---|---:|---:|---:|---:|
| `K=10` Baseline | 81,0 % | 32,7 / 63,8 tok/s | 409.483 | 1 h 47 min |
| `K=5` sin adaptador | 77,9 % | 41,4 / 81,1 tok/s | 482.112 | 1 h 39 min |
| `K=5` + Adaptador (R3-6M) | 82,4 % | 40,7 / 79,7 tok/s (+24,5 %) | 426.279 (−11,6 % vs K=5 sin curar) | 1 h 29 min |

El propio autor advierte de que las diferencias del benchmark son de una sola ejecución y caen dentro del ruido bootstrap (`p=0,824` frente a `K=10`; 9 ganadas, 11 perdidas, 50 empatadas). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- El adaptador ocupa 293 MB en disco y añade 193,5 MiB de VRAM por rango en TP=2, además de los requisitos del modelo base.
- La medición declarada se realizó en un Dual-Spark GB10 en TP=2; el parche admite objetivos de compilación `TARGET=spark` y `TARGET=pro6000`.
- VRAM total para inferencia: no disponible, porque no se especifican los requisitos del modelo base de 422B con cuantización `FITQ2-3.5bpw`.
- GPU recomendadas: no disponibles; el caso documentado usa GB10 en configuración dual.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: motor `NemoChonk-Engine` con el parche incluido (scripts `start-flash-fitq-tp2.sh` y `start-flash-tp4.sh` en Docker, o binario `nemochonk_engine` en bare-metal). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento medido: 40,7 tok/s de generación y 79,7 tok/s de pared en N=2 con `K=5` + adaptador; 32,7 / 63,8 tok/s con `K=10`.
- Requisito de despliegue adicional: el archivo `adapter.safetensors` debe copiarse a `build/` en el rango 0 y al directorio binario de cada nodo trabajador (por defecto `~/.cache/nemochonk-flash-tp4/bin/`).

## Comparativa con modelos similares

| Modelo | Cambio sobre el modelo base | Calidad (NeoBenchmark 70 tareas) | Velocidad (Gen tok/s) | Licencia |
|---|---|---:|---:|---|
| `NemoChonk-Flash-422B` `K=10` | Referencia, sin recorte | 81,0 % | 32,7 | No disponible |
| `K=5` sin adaptador | Enrutamiento de tronco a `K=5` | 77,9 % | 41,4 | No disponible |
| `K=5` + Adaptador R3-6M | Enrutamiento `K=5` + adaptador BF16 | 82,4 % | 40,7 | No disponible |

No se dispone de datos de otros modelos alternativos de la misma categoría (adaptadores de poda MoE o configuraciones equivalentes) en la información proporcionada. Para parámetros, contexto o disponibilidad de los dos primeros, consúltese la ficha del modelo base, no incluida aquí.

## Limitaciones y advertencias

- La mejora de puntuación (82,4 % frente al 81,0 % del `K=10`) es una única ejecución y está dentro del ruido bootstrap (`p=0,824`), por lo que no puede presentarse como una ganancia estadísticamente significativa.
- El adaptador no mejora el modelo base: solo mitiga la degradación del recorte `K=5`; sigue sujeto a las limitaciones propias del checkpoint `FITQ2-3.5bpw` (cuantización agresiva de 3,5 bits por peso), incluido el riesgo de alucinación y de pérdida de precisión numérica.
- Licencia no declarada: no hay autorización explícita para uso comercial ni condiciones de redistribución de los pesos base y del adaptador, lo que supone un riesgo en producción.
- Idiomas y longitud de contexto no declarados; no se puede garantizar cobertura multilingüe ni el tamaño efectivo de ventana.
- El despliegue no es estándar: exige aplicar el parche a `NemoChonk-Engine` (probado en el commit `8300e53`), compilar y copiar el adaptador a cada nodo trabajador; no hay soporte en motores convencionales como vLLM, llama.cpp u Ollama.
- Es necesaria la verificación de carga en todos los rangos: los registros deben mostrar `k_trunk=5, k_mtp=10` y las 36 capas MoE cargadas; en caso contrario, la configuración podría ejecutarse sin el adaptador y degradar la calidad a la del `K=5` sin curar (77,9 %).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto recién publicado sin validación independiente externa.
- Concurrencia de configuración: es necesario fijar `NC_TRUNK_TOP_K=5` y `NC_ADAPTER_PATH` de forma consistente; volver a `K=10` requiere desactivar ambas variables y reiniciar el servidor.

## Enlaces

- Hugging Face: https://huggingface.co/azampatti/NemoChonk-Flash-422B-K5-Adapter
- GitHub (parche y guía): https://github.com/azampatti/NemoChonk-Flash-422B-K5-Adapter
- Motor upstream `NemoChonk-Engine`: https://github.com/MiaAI-Lab/NemoChonk-Engine
- Modelo base: https://huggingface.co/Mia-AiLab/NemoChonk-Flash-422B-A24B-Preview-FITQ2-3.5bpw
