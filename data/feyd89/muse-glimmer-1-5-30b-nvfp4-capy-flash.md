# Feyd89/Muse-Glimmer-1.5-30B-NVFP4-capy-flash

## Resumen
Muse-Glimmer-1.5-30B-NVFP4-capy-flash es un artefacto listo para servir de Muse Glimmer 1.5 (30B parametros, desarrollado por Meta Superintelligence Labs) convertido al formato propietario `.ninfer` de capy-flash v0.19.0, un motor de inferencia orientado a ejecutar modelos en GPUs consumer con soporte NVFP4. El repositorio no re-cuantiza los pesos: empaqueta el checkpoint NVFP4 oficial de Meta (entrenado con cuantizacion en el bucle) junto con el drafter DFlash2 de decodificacion especulativa en un unico fichero de 17,57 GB.

El objetivo de esta variante es ejecutar un modelo de 30B en dos GPUs de 16 GB mediante tensor parallelism (`--tp 2`), con toda la inferencia en GPU y sin uso de CPU o RAM del host mas alla del embedding. Incluye soporte de hasta 1.048.576 tokens de contexto en configuracion maxima, con una ventana local de 2.048 tokens en 39 de las 52 capas y solo 13 capas globales cuya cache crece con el contexto (6.656 bytes por token y tarjeta).

Es relevante porque democratiza el despliegue de un modelo de 30B cuantizado a W4A4/W4A16 en hardware consumo (validado en dos RTX 5070 Ti) con decodificacion especulativa integrada y endpoints compatibles con OpenAI y Anthropic, algo poco habitual en modelos de este tamano bajo licencia Apache 2.0.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion hibrida: 39 capas de ventana local (2.048 tokens) y 13 capas globales; 52 capas de proyecciones feed-forward |
| Parametros totales | 30B (modelo base Muse-Glimmer-1.5-30B); el artefacto contiene 709 parametros verificados |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1.048.576 tokens en configuracion maxima; 786.432 tokens por defecto en el lanzador (`--tp 2`) |
| Tipos de cuantizacion | NVFP4 W4A4 (prompt > 16 tokens) con activaciones BF16 en decodificacion; NVFP4 W4A16 para el drafter; BF16 para normas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con USAGE_POLICY.md heredado de Meta) |
| Formato de pesos | `.ninfer` (formato propietario de capy-flash); 17.569.780.740 bytes |

## Arquitectura y entrenamiento
El modelo base es un transformer de 30B con un patron de atencion hibrida: tres de cada cuatro capas atienden sobre una ventana fija de 2.048 tokens con cache de tamano constante, y solo las 13 capas globales mantienen cache que crece con el contexto. El checkpoint oficial NVFP4 de Meta fue entrenado con cuantizacion en el bucle (quantization in the loop), con codigos E2M1, una escala E4M3 por cada 16 elementos y divisor por tensor.

Sobre ese checkpoint se anade un drafter DFlash2 de 5 capas con selector de candidatos, cuyas proyecciones estan en NVFP4 W4A16 y BF16, y que comparte embedding y cabeza de salida con el modelo objetivo. capy-flash lo usa con `--spec auto` para decodificacion especulativa: cada paso de decodificacion bien genera una ronda de 7 borradores (7 o 15 desde v0.20.0) verificados, bien ejecuta un paso ordinario, eligiendo en funcion de la tasa de aceptacion y del coste medido en tiempo de ejecucion. Desde v0.19.1 una ronda cuesta entre 1,5 y 1,6 pasos ordinarios en contextos de hasta 786k tokens.

La conversion al formato `.ninfer` fue verificada parametro a parametro por `tools/ref_gl/check_conversion.py`: 0 diferencias en bytes de codigo, escalas, divisores, normas y filas de relleno de la cabeza (202.240 filas tras anadir 192 vacias). El proceso tarda 33 segundos en un Ryzen 9 9900X.

## Capacidades
- Generacion de texto en modo chat con plantilla Jinja del release (`chat_template.jinja`).
- Razonamiento y resolucion de problemas aritmeticos mediante la plantilla de chat estandar (el ejemplo del README consulta 17*23).
- Decodificacion especulativa automatica con el drafter DFlash2 integrado; el texto greedy es identico con y sin drafter.
- Servicio de endpoints compatibles con OpenAI y Anthropic en el puerto 8080.
- Gestion de concurrencia de hasta 16 peticiones simultaneas (capy-flash v0.19.1+), compartiendo cache de contexto y permitiendo que hasta 4 borradores trabajen en paralelo.
- Contexto extenso hasta 1.048.576 tokens (`NINFER_MAX_CONTEXT=1048576`) o 786.432 por defecto.
- KV cache en precision reducida opcional `k8v4` (claves en 8 bits, valores en 4 bits) para las capas globales.
- Vision: NO incluida en este artefacto; el repositorio hermano `Muse-Glimmer-1.5-30B-NVFP4-Vision-capy-flash` o el script `add_vision.py` la anaden.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Idiomas: no disponible en la informacion proporcionada.

## Casos de uso
- Atencion al cliente automatizada con contexto largo: las 13 capas globales y el launcher permiten servir 786k tokens de contexto, lo que permite mantener historiales multi-turno extensos y documentos de soporte en la misma conversacion. Con la opcion `k8v4` se liberan 3,7 GiB por tarjeta para contextos mayores.
- Procesado de documentos extensos y analisis de contratos: el modelo puede ingerir prompts largos divididos en trozos de mas de 16 tokens, momento en el que el checkpoint aplica W4A4 y accelera la fase de prompt.
- Despliegue economico en hardware consumo: dos RTX 5070 Ti (16 GB cada una) sirven un modelo de 30B sin usar CPU ni RAM del host, valido para laboratorios y PYMEs sin presupuesto de A100/H100.
- Inferencia en produccion con API comoda: el lanzador expone endpoints OpenAI y Anthropic compatibles en el puerto 8080, lo que permite enchufar clientes existentes sin reescribir integraciones.
- Razonamiento con decodificacion especulativa de bajo coste: con `--spec auto`, una ronda cuesta 1,5-1,6 pasos ordinarios hasta 786k tokens de contexto, lo que reduces el coste de decodificacion en tareas de generacion larga sin afectar al resultado greedy.
- Evaluacion de modelos cuantizados en servidor: util para investigadores que necesitan medir degradaciones reales comparando el comportamiento del checkpoint NVFP4 oficial con la version BF16, sin introducir cuantizacion adicional en la conversion.
- Servicio multi-usuario con hasta 16 peticiones concurrentes: con `--max-concurrency 3` o mas, varias consultas comparten cache de contexto y hasta cuatro borradores se lanzan en paralelo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

Datos de rendimiento operativo mencionados en la model card:
- Una ronda de decodificacion especulativa cuesta entre 1,5 y 1,6 pasos ordinarios en contextos de hasta 786k tokens (v0.19.1+).
- Cache de las 13 capas globales: 6.656 bytes por token y tarjeta.
- Tiempo de conversion del checkpoint a `.ninfer`: 33 s en Ryzen 9 9900X.
- 709 parametros verificados en la conversion con 0 diferencias respecto al checkpoint.
- Con contexto completo de 1.048.576 tokens quedan ~0,25 GiB libres por tarjeta; con `k8v4` quedan 3,7 GiB libres.

## Requisitos de hardware
- VRAM: dos GPUs sm_120 de 16 GB cada una (validado en dos RTX 5070 Ti); no se necesita peer-to-peer. En tensor parallel (`--tp 2`) la inferencia es completamente en GPU (excepto el token embedding, que reside en RAM del host).
- GPU recomendadas: dos RTX 5070 Ti o equivalentes sm_120 de 16 GB; no hay soporte para A100, H100 ni RTX 4090, ya que el motor exige sm_120 y CUDA 13.1 (driver R580 o superior).
- Caben en GPU consumer: si, en dos RTX 5070 Ti de 16 GB.
- Sistema operativo: Linux x86_64.
- Disco: 21 GB libres (el artefacto pesa 17,57 GB).
- Software: capy-flash v0.19.0 o superior; opcion `--kv-dtype k8v4` requiere v0.21.0+; concurrencia requiere v0.19.1+.
- Despliegue: `serve-muse-glimmer.sh` de capy-flash expone endpoints OpenAI/Anthropic en el puerto 8080; no hay soporte conocido para vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: no se han publicado medidas absolutas de tokens por segundo; solo la relacion entre coste de ronda especulativa y paso ordinario (1,5-1,6x).

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Hardware minimo | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-NVFP4-capy-flash (este) | 30B | 786k / 1.048.576 tokens | Apache 2.0 | 2x sm_120 16 GB | Hugging Face, formato `.ninfer` |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | 30B | no disponible | Apache 2.0 | no disponible | Hugging Face, checkpoint original NVFP4 |
| meta-models/Muse-Glimmer-1.5-30B | 30B | no disponible | Apache 2.0 | no disponible | Hugging Face, BF16 |
| Otros modelos de 30B comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Requiere dos GPUs sm_120 especificamente (no funciona en A100, H100 ni RTX 4090) y CUDA 13.1 con driver R580 o superior, lo que excluye gran parte del parque de GPUs datacenter y consumer anteriores.
- El formato `.ninfer` es propietario de capy-flash: no es portable a vLLM, llama.cpp, Ollama, TGI ni otras herramientas de inferencia.
- La version de contexto maximo (1.048.576 tokens) deja tan solo ~0,25 GiB libres por tarjeta; solo es viable en GPUs que no ejecuten nada mas. La opcion `k8v4` mitiga esto (3,7 GiB libres) pero introduce precision reducida con posible degradacion de calidad.
- Vision no incluida en este artefacto; debe usarse el artefacto hermano con vision o ejecutar `add_vision.py`.
- No se publican benchmarks de MMLU, HumanEval, GSM8K ni similares; la unica garantia es que el texto greedy con y sin drafter es identico.
- La cuantizacion NVFP4 W4A4 degrada inevitablemente la fidelidad respecto al BF16 original; el checkpoint fue entrenado con quantizacion en el bucle, pero no hay datos publicos de la magnitud de la perdida.
- Idiomas soportados: no disponible; no se puede asumir multilingue sin evaluacion.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada.
- La licencia es Apache 2.0, pero se incluye `USAGE_POLICY.md` heredado de Meta que puede imponer restricciones adicionales al uso comercial; revisar antes de produccion.
- Una peticion a la vez por defecto; la concurrencia (hasta 16) comparte cache de contexto y puede degradar la latencia individual.
- El modelo base puede tener sesgos no documentados en la informacion disponible.

## Enlaces
- Hugging Face (este artefacto): https://huggingface.co/Feyd89/Muse-Glimmer-1.5-30B-NVFP4-capy-flash
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Checkpoint NVFP4 oficial: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Drafter DFlash2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Artefacto con vision: https://huggingface.co/Feyd89/Muse-Glimmer-1.5-30B-NVFP4-Vision-capy-flash
- Motor capy-flash: https://github.com/ValerioDolci/capy-flash
