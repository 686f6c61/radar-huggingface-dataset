# addiesam/DeepSeek-V4-Pro-Qwen3.5-9B_qvb8r_1e-3

## Resumen

DeepSeek-V4-Pro-Qwen3.5-9B_qvb8r_1e-3 es un paquete de pesos cuantizados del modelo Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B, un fine-tune de Qwen3.5-9B con capacidad de entrada de vision (pipeline image-text-to-text). Lo publica el investigador independiente addiesam (Dr. Addie Sam) dentro del ecosistema QVB8, un motor de inferencia propio y un formato de compresion con cota de error L∞ certificada. El paquete no es un modelo entrenado desde cero ni un fine-tune nuevo: es una version comprimida de los pesos del modelo base, pensada para ejecutarse exclusivamente en el motor QVB8.

La propuesta tecnica central es la compresion con garantia de error maximo. Para cada peso restaurado, la diferencia contra el valor original en bf16 es inferior a tau = 0.001, y el error maximo observado se registra en el manifest (0.000999928). El formato QVB8r almacena los mismos pesos certificados que QVB8 pero en aproximadamente un 20 % menos de bytes (de 7,20 GB a 5,76 GB en tensores comprimidos), con un promedio de 5,01 bits por peso sobre los tensores comprimidos.

El interes practico es claro: el pack ocupa 6,7 GB en disco (5,76 GB de tensores comprimidos), de modo que un modelo de 9B con torre de vision cabe en una GPU de 8 GB, y el motor puede mantener la cache KV en RAM del sistema en lugar de VRAM. La contrapartida es que requiere un runtime no estandar: no carga en transformers ni en otros motores, solo en QVB8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de Qwen3.5-9B con torre de vision); detalles internos no disponibles |
| Parametros totales | 457.092.848 (dato real de safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QVB8r (210 tensores) y QVB8 (48 tensores pequenos: `in_proj_a`, `in_proj_b`, mantenidos por diseno); promedio de 5,01 bits por peso en los tensores comprimidos |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | QVB8r + QVB8 (no safetensors estandar para carga directa, pese al tag; requiere el motor QVB8) |

## Arquitectura y entrenamiento

El modelo subyacente es un fine-tune de Qwen3.5-9B realizado por Jackrong, con soporte de entrada de imagen (pipeline image-text-to-text), lo que implica una torre de vision acoplada al transformer de lenguaje. La model card no detalla la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo base y no se reproducen en este paquete.

La innovacion de este repositorio no esta en el entrenamiento sino en la compresion. Se parte del pack QVB8 con tau = 1e-3 y se transcodifica a QVB8r re-codificando cada identificador de banda de forma sin perdidas, escribiendo, releyendo desde disco y verificando en GPU. La certificacion (`max_err` por tensor) es la del pack QVB8 original. No se usa datos de calibracion. El resultado son 258 tensores comprimidos con cota L∞: ningun tensor puede superar tau, y el error maximo encontrado se almacena en `manifest.json`. El motor QVB8 decodifica los pesos comprimidos en la GPU dentro de sus propios kernels CUDA.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline conversational).
- Entrada de imagen junto a texto (image-text-to-text): el pack incluye la torre de vision y los ficheros densos asociados.
- Razonamiento y codigo: heredados de Qwen3.5-9B segun el fine-tune de Jackrong; sin datos especificos en la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Despliegue en GPU de consumo de 8 GB: el pack ocupa 6,7 GB en disco y los tensores comprimidos 5,76 GB, por lo que un modelo de 9B con vision puede ejecutarse en tarjetas de 8 GB mediante el motor QVB8, algo inviable con los pesos bf16 originales.
- Servicio multimodal con cache KV en DRAM: al poder residir la cache de clave-valor en RAM del sistema, se liberan VRAM para los pesos y se habilitan conversaciones largas o lote mayor en hardware limitado.
- Investigacion en compresion con garantias: util como referencia reproducible para validar la cota L∞ (tau = 0.001, error maximo 0.000999928) y comparar QVB8 frente a QVB8r en igualdad de pesos restaurados.
- Prototipado de asistentes con vision en estaciones de trabajo modestas: permite probar flujos image-text-to-text sin acceso a A100/H100, a costa de adoptar el runtime QVB8.
- Evaluacion de degradacion por cuantizacion: al ser los pesos restaurados identicos a los del pack QVB8 con el mismo tau, sirve para aislar el efecto del formato (bytes) del efecto de la cota de error.
- Docencia y experimentacion con formatos de compresion certificada: el repositorio incluye `escape_tables.json` y `manifest.json`, utiles para estudiar la codificacion por bandas y la verificacion en GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: cabe en una GPU de 8 GB segun el autor (tensores comprimidos 5,76 GB; 6,7 GB con torre de vision y ficheros densos).
- GPU recomendadas: no se especifican modelos concretos; el requisito declarado es una GPU de 8 GB compatible con los kernels CUDA del motor QVB8.
- GPU de consumo: si, en tarjetas de 8 GB; modelos concretos no disponibles.
- Cache KV: puede alojarse en RAM del sistema (DRAM) en lugar de VRAM, segun el motor.
- Opciones de despliegue: exclusivamente el motor QVB8 (github.com/addiesam/qvb8, release mas reciente que lea el formato qvb8r). No carga en transformers, llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-9B_qvb8r_1e-3 | 457.092.848 (segun safetensors) | no disponible | QVB8r/QVB8, solo motor QVB8 | Apache-2.0 | Hugging Face, 0 descargas |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B (base) | no disponible | no disponible | bf16, transformers | Apache-2.0 (heredada) | Hugging Face |
| Qwen/Qwen3.5-9B (origen) | no disponible | no disponible | safetensors, transformers y ecosistema estandar | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Dependencia total del runtime: el pack no carga en transformers ni en otros motores; solo funciona con el motor QVB8 y su release mas reciente.
- La cota L∞ cubre unicamente los pesos almacenados; no garantiza que las respuestas del modelo sean identicas a las del original ni que sean correctas.
- Diferencias numericas por orden de operaciones en coma flotante en GPU, tamano de lote y motor de inferencia pueden alterar las salidas.
- Sin datos de calibracion: la compresion no se ajusta al modelo, lo que puede afectar a capas sensibles aunque la cota por peso se respete.
- Idiomas soportados no declarados: riesgo de comportamiento irregular fuera de los idiomas del modelo base.
- Sin benchmarks publicados ni descargas: no hay evidencia empirica de calidad en tareas concretas.
- Repositorio con 0 descargas y 0 likes: ecosistema muy incipiente, con soporte comunitario limitado.
- El autor no ofrece garantia alguna; conviene revisar el disclaimer completo del motor antes de un uso en produccion.
- Licencia Apache-2.0 heredada del modelo base: permite uso comercial, pero debe conservarse la atribucion correspondiente.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/addiesam/DeepSeek-V4-Pro-Qwen3.5-9B_qvb8r_1e-3
- Modelo base: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B
- Modelo origen: https://huggingface.co/Qwen/Qwen3.5-9B
- Motor QVB8: https://github.com/addiesam/qvb8
- Paper I: https://doi.org/10.5281/zenodo.23815007
- Paper II: https://doi.org/10.5281/zenodo.23816044
- Patrocinio del autor: https://github.com/sponsors/addiesam
