# florian862-art/DeepSeek-V4.1-Flash-1214-STQ-Experimental

## Resumen

DeepSeek-V4.1-Flash-1214-STQ-Experimental es un artefacto de prueba publicado por el usuario florian862-art, derivado por cuantizacion del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214. No es un modelo entrenado desde cero, sino un contenedor experimental en formato `.basalt` v2 (single-file) pensado unicamente para que los mantenedores y revisores de Basalt validen la compatibilidad de un formato en desarrollo asociado al pull request #4092 del repositorio jesdga95/basalt.

El modelo base es un transformer de tipo Mixture-of-Experts (MoE) multimodal, con soporte de entrada imagen-texto y salida de texto. El artefacto empaqueta el backbone no-experto en MXFP8/BF16, el proyector de vision en BF16, un drafter DSpark en Q8_0 y una tabla Engram en Q6_K con streaming por NVMe (`--ple-io direct`), todo dentro de un unico archivo de 266,828 GiB. La licencia es MIT, heredada del modelo base.

Su relevancia es estrictamente tecnica y de investigacion: sirve como referencia para probar el formato STQ (PAIR1) y el motor Basalt en su rama de desarrollo. El propio autor advierte de que el archivo falla al cargar en todas las versiones publicadas de Basalt y de cualquier otro motor de inferencia, y que no debe usarse en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal, con backbone no-experto en MXFP8/BF16, proyector de vision BF16, drafter DSpark y tabla Engram |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | STQ (PAIR1); componentes internos: MXFP8/BF16 (backbone), BF16 (proyector de vision), Q8_0 (drafter DSpark), Q6_K (tabla Engram con streaming NVMe) |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | `.basalt` v2 (contenedor single-file, 286.504.195.291 bytes / 266,828 GiB) |

## Arquitectura y entrenamiento

El artefacto no incluye informacion sobre el entrenamiento del modelo base: no se detallan numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Lo que si se documenta es la composicion del contenedor cuantizado: un backbone de expertos no-experto en precision mixta MXFP8/BF16, un proyector de vision en BF16 para la modalidad imagen-texto, un drafter DSpark en Q8_0 (previsiblemente para decodificacion especulativa, aunque el autor no lo explicita) y una tabla Engram en Q6_K leida por streaming desde NVMe mediante la opcion `--ple-io direct`. El formato STQ (PAIR1) procede del proyecto beamivalice/sushi, construido a su vez sobre turboderp-org/exllamav3, y el contenedor `.basalt` deriva del fork jesdga95/basalt de Niko1221/Strata.

La innovacion tecnica destacable es el propio formato: un unico archivo autocontenido que agrupa pesos, tokenizer y plantilla de chat, con soporte de streaming de la tabla Engram desde disco para reducir la huella en memoria. No se dispone de detalles sobre mecanismos de atencion, decodificacion especulativa efectiva ni tecnicas de entrenamiento del modelo base.

## Capacidades

- Generacion de texto e inferencia multimodal imagen-texto (pipeline declarado `image-text-to-text`).
- Razonamiento y generacion de codigo: inferidos del modelo base DeepSeek, aunque no verificados en este artefacto.
- Soporte multilingue limitado a ingles y chino (`en`, `zh`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, audio, etc.): no disponible en la informacion proporcionada.
- Advertencia: al ser un artefacto de prueba que no carga en motores publicados, ninguna de estas capacidades es verificable en la practica con el archivo actual.

## Casos de uso

- Validacion de compatibilidad de formato: el caso de uso real y documentado. Los revisores del PR #4092 de Basalt descargan el archivo y comprueban que el motor en desarrollo lo carga, verifica el SHA-256 y ejecuta inferencias de prueba.
- Pruebas de regresion del motor Basalt: usar el artefacto como fixture para detectar roturas en el parser del contenedor `.basalt` v2, en la lectura de la tabla Engram por streaming NVMe o en la carga del drafter DSpark.
- Auditoria de integridad de cuantizacion: comparar los pesos MXFP8/BF16, Q8_0 y Q6_K empaquetados frente al modelo base para validar la implementacion de STQ (PAIR1) en el pipeline de cuantizacion.
- Evaluacion de streaming de tablas desde disco: el componente Engram con `--ple-io direct` permite medir latencia y throughput de lectura NVMe en un escenario controlado, util para disenar despliegues con memoria limitada.
- Referencia para desarrolladores de formatos: sirve como ejemplo de contenedor single-file con tokenizer y plantilla de chat embebidos, util para quien disene herramientas de conversion o inspeccion de pesos.
- Base para pruebas de multimodalidad en el motor: el proyector de vision BF16 permite comprobar que el pipeline imagen-texto del motor en desarrollo gestiona correctamente la entrada de imagenes.
- Uso en produccion: descartado explicitamente por el autor; para despliegues reales recomienda el repositorio estable `florian862-art/DeepSeek-V4.1-Flash-1214-STQ-Basalt`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: el archivo unico ocupa 266,828 GiB (286.504.195.291 bytes); se necesita espacio en disco equivalente mas margen para la verificacion SHA-256.
- VRAM estimada para inferencia: no disponible. El contenedor usa streaming NVMe para la tabla Engram, lo que sugiere que parte de los pesos no reside en memoria, pero no se documenta la huella real en VRAM.
- GPU recomendadas: no disponible. Por el tamano del artefacto y el uso de MXFP8, cabe esperar GPUs de centro de datos (A100, H100) o, como minimo, GPUs consumer de gama alta con suficiente VRAM y soporte de precision mixta, pero no hay datos confirmados.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: unicamente Basalt en la rama del PR #4092; el autor indica que falla en todas las versiones publicadas de Basalt y en cualquier otro motor (vLLM, llama.cpp, Ollama, TGI no son compatibles con el formato `.basalt`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-STQ-Experimental | no disponible | no disponible | `.basalt` v2 (STQ/PAIR1) | MIT | Solo para pruebas en Basalt PR #4092 |
| florian862-art/DeepSeek-V4.1-Flash-1214-STQ-Basalt | no disponible | no disponible | `.basalt` (packs estables) | MIT | Publicado, uso con Basalt estable |
| jesdga/DeepSeek-V4.1-Flash-1214-Basalt | no disponible | no disponible | `.basalt` | MIT | Publicado |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | safetensors (presumible, no confirmado) | MIT | Modelo base oficial |

Los cuatro comparten el mismo modelo base y licencia MIT; la diferencia esta en el formato de empaquetado y en la madurez del motor que los carga. No se dispone de datos de parametros, contexto ni rendimiento para ninguno de ellos en la informacion proporcionada.

## Limitaciones y advertencias

- El artefacto no carga en ninguna version publicada de Basalt ni en otros motores de inferencia; solo funciona con la rama del PR #4092.
- No es apto para uso general ni produccion; el autor advierte de que las especificaciones, caracteristicas de calidad y disponibilidad pueden cambiar o desaparecer sin aviso.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; no hay evaluaciones publicadas.
- Limitaciones de contexto e idioma: solo se declaran ingles y chino; la longitud de contexto no esta documentada.
- Restricciones de licencia: MIT, permisiva para uso comercial, pero el artefacto es un trabajo comunitario no oficial y no esta afiliado ni respaldado por DeepSeek, beamster/Sushi ni Basalt.
- Caveat de produccion: para despliegues reales debe usarse el repositorio estable `florian862-art/DeepSeek-V4.1-Flash-1214-STQ-Basalt` o el modelo base oficial.
- El contenedor incluye componentes de terceros (Sushi, exllamav3, Basalt/Strata) cuyas licencias MIT se detallan en el archivo NOTICE; conviene revisarlas antes de redistribuir.

## Enlaces

- Hugging Face: https://huggingface.co/florian862-art/DeepSeek-V4.1-Flash-1214-STQ-Experimental
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio estable recomendado: https://huggingface.co/florian862-art/DeepSeek-V4.1-Flash-1214-STQ-Basalt
- Pull request de Basalt: https://github.com/jesdga95/basalt/pull/4092
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Fork Strata: https://github.com/Niko1221/Strata
- Especificacion STQ (PAIR1): https://github.com/beamivalice/sushi
- exllamav3: https://github.com/turboderp-org/exllamav3
- Pack Basalt de jesdga: https://huggingface.co/jesdga/DeepSeek-V4.1-Flash-1214-Basalt
- Licencia: https://huggingface.co/florian862-art/DeepSeek-V4.1-Flash-1214-STQ-Experimental/blob/main/LICENSE
