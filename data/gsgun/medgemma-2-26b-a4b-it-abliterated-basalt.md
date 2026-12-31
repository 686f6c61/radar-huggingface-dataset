# gsgun/MedGemma-2-26B-A4B-it-abliterated-Basalt

## Resumen

MedGemma-2-26B-A4B-it-abliterated-Basalt es un empaquetado en formato Basalt NVFP4 del modelo base google/medgemma-2-26B-A4B-it tras aplicar abliteration con Abliterix v1.12.2. Lo publica el usuario gsgun dentro de su proyecto LLMRecipes y esta optimizado para ejecutarse en GPU RTX PRO 6000 Blackwell (arquitectura sm_120) con cuantizacion NVFP4 y decodificacion especulativa mediante un drafter. El modelo base procede de la familia MedGemma-2 de Google, orientada a tareas clinicas y biomedicas.

El repositorio ocupa 36,4 GB e incluye dos variantes en formato `.basalt`: una sin drafter (14,2 GiB en GPU y 1,4 GiB de expertos en RAM) y otra con drafter (14,6 GiB en GPU). El modelo es de tipo Mixture-of-Experts (la nomenclatura A4B indica parametros activos reducidos respecto al total de 26B) y soporta vision dinamica, KV cache en FP8 y una ventana configurable de hasta 262.144 tokens. La relevancia actual radica en que permite desplegar un modelo medico de 26B en una unica GPU Blackwell con throughput medido de hasta 384,2 tok/s (mediana) en decodificacion.

Es importante senalar que este no es un modelo oficial de Google, que la licencia HAI-DEF impone restricciones de uso, y que la abliteration elimina mecanismos de rechazo, lo que agrava los riesgos en un dominio clinico. No hay informacion disponible sobre parametros activos concretos, idiomas soportados ni datos de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (nomenclatura A4B; detalles de capas no disponibles) |
| Parametros totales | 26B |
| Parametros activos | A4B (valor numerico exacto no disponible) |
| Longitud de contexto | 262.144 tokens (configurable con `--max-context`) |
| Tipos de cuantizacion | NVFP4 (pack Basalt v0.11.0); KV cache en FP8 |
| Idiomas soportados | no disponible |
| Licencia | HAI-DEF (Health AI Developer Foundations Terms of Use) |
| Formato de pesos | Basalt NVFP4 (`.basalt`) |

## Arquitectura y entrenamiento

Arquitectura Mixture-of-Experts derivada de google/medgemma-2-26B-A4B-it, con 26B parametros totales y un subconjunto activo designado por la nomenclatura A4B. El empaquetado Basalt v0.11.0 aplica cuantizacion NVFP4 con planificacion de colocacion por GPU (14,2 GiB en CUDA y 1,4 GiB de expertos en RAM) y soporta vision dinamica. Una de las variantes incluye un drafter para decodificacion especulativa, con tasa de aceptacion de borradores de 714/1243 en las pruebas del autor.

No hay informacion disponible sobre el numero de tokens de entrenamiento, composicion del dataset, procesos de RLHF/DPO ni otras innovaciones tecnicas del modelo base. La modificacion aplicada por el autor es eliminar las capas de rechazo mediante Abliterix v1.12.2, cuyo manifiesto se incluye en el directorio `reproduce/`.

## Capacidades

- Generacion de texto y razonamiento general, orientado al dominio medico por el modelo base.
- Procesamiento de imagenes con vision dinamica (activada con `--vision dynamic` en la variante drafter).
- Ventana de contexto extensa de hasta 262.144 tokens para historiales clinicos o documentos largos.
- Decodificacion especulativa con drafter para acelerar la generacion.
- KV cache en FP8 para reducir huella de memoria.
- No se ha informado sobre soporte de tool calling, function calling, agentes o modo thinking.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistencia en documentacion clinica: el modelo puede procesar historiales medicos extensos (hasta 262.144 tokens) para resumir o extraer informacion estructurada. La abliteration permite generar contenido sensible sin rechazos, aunque esto conlleva riesgos legales y de seguridad.
- Analisis de imagenes medicas asistido: la variante con vision dinamica puede apoyar la revision de radiografias o imagenes de patologia junto a texto clinico, siempre con supervision humana.
- Investigacion bioinformatica textual: procesamiento de articulos y protocolos de gran longitud para extraccion de entidades o resumenes automatizados.
- Evaluacion interna de modelos medicos: el repo permite comparar el comportamiento del modelo abliterated frente a la version original en entornos controlados.
- Despliegue local en hospitales o centros de investigacion con GPU RTX PRO 6000: la cuantizacion NVFP4 permite ejecutar el modelo en una unica GPU sin depender de servicios en la nube, un requisito habitual en entornos con datos sensibles.
- Generacion acelerada en tiempo real: con el drafter activo se obtienen unos 384 tok/s en produccion (mediana), adecuado para interfaces conversacionales con multiples usuarios (`--max-running 6`).
- Pruebas de robustez y red-teaming: como modelo abliterated puede utilizarse como sujeto de prueba para evaluar filtros y politicas de seguridad en aplicaciones medicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta mediciones de rendimiento de inferencia:

| Medicion | Valor |
|---|---|
| Decodificacion sin drafter (:8893) | 257,8 tok/s mediana (n=6, rango 217,4–288,0) |
| Decodificacion con drafter (:8892) | 384,2 tok/s mediana (n=6, rango 293,6–445,3) |
| Aceptacion de borradores | 714/1243 |
| cuda-xray llmprobe ABBA (baseline) | 251,6 tok/s mediana |
| cuda-xray llmprobe ABBA (candidato) | 303,2 tok/s mediana (gate REJECTED_DRIFT) |
| Paridad de salida | 3/3 |
| Tiempo de carga | ~135–183 s, ~100–150 MB/s |

Condiciones: greedy (temperature=0), max_tokens=200, contexto 262.144, KV FP8, `--max-running 6`, GPU compartida con otros procesos.

## Requisitos de hardware

- VRAM estimada: 14,2 GiB para la variante sin drafter y 14,6 GiB con drafter, mas 1,4 GiB de expertos en RAM del sistema.
- GPU objetivo: RTX PRO 6000 Blackwell (sm_120), driver 621.14.
- No se ha verificado compatibilidad con otras GPU; la cuantizacion NVFP4 requiere soporte de hardware correspondiente.
- Opciones de despliegue: servidor `basalt serve` (libreria basalt). No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: ver tabla de benchmarks (hasta 384,2 tok/s con drafter).
- Con `--kv-pool full` se reservan 9,36 GiB de KV al arranque sin reducir el spill de expertos a RAM.
- Carga del modelo: ~135–183 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formatos |
|---|---|---|---|---|---|
| MedGemma-2-26B-A4B-it-abliterated-Basalt | 26B totales (A4B activos) | 262.144 | 257,8–384,2 tok/s en RTX PRO 6000 | HAI-DEF | Basalt NVFP4 |
| google/medgemma-2-26B-A4B-it (base) | 26B totales (A4B activos) | no disponible en esta ficha | no disponible | HAI-DEF | safetensors (presupuesto) |
| Otras variantes abliterated de MedGemma | no disponible | no disponible | no disponible | HAI-DEF | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con modelos de la misma categoria en benchmarks.

## Limitaciones y advertencias

- La abliteration elimina las capas de rechazo del modelo, lo que puede incrementar el riesgo de generar contenido inseguro o inapropiado, especialmente en un ambito medico y regulatorio.
- Riesgo de alucinacion inherente a los LLM; en contextos clinicos cualquier salida debe ser verificada por profesionales.
- La licencia HAI-DEF impone condiciones de uso especificas; es obligatorio revisar los terminos de Health AI Developer Foundations antes de cualquier uso comercial o clinico.
- No es un modelo oficial de Google, y el autor declara explicitamente que las modificaciones no cuentan con respaldo del fabricante.
- La cuantizacion NVFP4 y el formato Basalt estan orientados a hardware Blackwell sm_120; el despliegue en otras GPU no esta verificado.
- El modelo vierte 1,4 GiB de expertos a RAM del sistema, por lo que no es completamente residente en GPU sin penalizacion.
- La tasa de aceptacion del drafter (714/1243) implica que parte de las propuestas se descartan, con impacto en latencia variable.
- No hay informacion sobre idiomas soportados; no se garantiza calidad en castellano.
- Las mediciones de rendimiento se tomaron en una GPU compartida, por lo que los valores pueden variar segun la carga concurrente.

## Enlaces

- Hugging Face: https://huggingface.co/gsgun/MedGemma-2-26B-A4B-it-abliterated-Basalt
- Repositorio LLMRecipes (receta de despliegue): https://github.com/gsgun/LLMRecipes/tree/main/medgemma2-26b-a4b-ablit-basalt-rtx-pro-6000
- Modelo base: google/medgemma-2-26B-A4B-it (en Hugging Face)
- Terminos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
