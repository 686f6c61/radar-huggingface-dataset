# alecscash/Qwen4-35B-A3B-Fable-5-Coding-Distilled-Q4_K_M-Basalt

## Resumen

Qwen4-35B-A3B-Fable-5-Coding-Distilled-Q4_K_M-Basalt es un paquete de pesos cuantizados en formato nativo `.basalt` del modelo Qwen4-35B-A3B Fable-5 Coding Distilled, un ajuste fino orientado a codigo sobre la arquitectura MoE Qwen4-35B-A3B de Qwen. El repositorio lo publica el usuario alecscash y es exclusivamente una conversion de formato desde el GGUF Q4_K_M original de banyohavlusu23, no un nuevo entrenamiento.

El paquete incorpora dos activos que el GGUF de origen no traia: la tabla `per_layer_token_embd.weight` (PLE, cuantizada en `IQ4_NL`) y un proyector de vision de Qwen4-35B-A3B, lo que habilita el modo multimodal `image-text-to-text`. El binario ocupa unos 32,67 GiB (35 080 981 088 bytes) y esta pensado para el motor de inferencia Basalt sobre GPUs NVIDIA Blackwell, incluidas las RTX de la serie 50.

Su relevancia es acotada pero concreta: permite ejecutar en Blackwell un MoE de 35B con vision activada mediante Basalt, un motor que no lee GGUF. No es compatible con llama.cpp ni con Ollama, y el autor no ha publicado ninguna evaluacion de calidad ni de velocidad de esta conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4-35B-A3B, mezcla de expertos (`qwen4exp`) |
| Parametros totales | 35B (segun el nombre del modelo; no se detalla en la model card) |
| Parametros activos | ~3B (A3B, segun el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (origen GGUF); tabla PLE en `IQ4_NL`; conversion con `--compat-bf16` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (formato nativo del motor Basalt) |
| Tamano del archivo | 35 080 981 088 bytes (~32,67 GiB) |
| Tamano del repositorio | 57,7 GB |
| Vision | Incluida (proyector Qwen4-35B-A3B) |
| Drafter | No incluido (se omite la capa `blk.40` next-n del GGUF) |
| Motor compatible | Basalt v0.8.0 / v0.10.0 |
| Hardware objetivo | NVIDIA Blackwell (RTX serie 50 y superiores) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos `qwen4exp` de Qwen, con 35B de parametros totales y aproximadamente 3B activos por token segun la nomenclatura A3B. El ajuste fino Fable-5 Coding Distilled fue realizado por banyohavlusu23 a partir de Qwen4-35B-A3B, con datos orientados a programacion; la model card de este repositorio remite al autor original para los detalles de entrenamiento y no aporta informacion sobre numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

La conversion a `.basalt` se hizo con `tools/convert/convert.py` del proyecto Basalt usando las opciones `--gguf` y `--compat-bf16`, y anadiendo a continuacion los activos compatibles de PLE y vision. La tabla PLE se cuantizo en `IQ4_NL` y se tomo de un paquete Basalt de Qwen4-35B-A3B. El drafter de decodificacion especulativa (`blk.40`) presente en el GGUF original se descarto durante la conversion, por lo que no hay decodificacion especulativa nativa en este paquete.

## Capacidades

- Generacion de texto y codigo, con especializacion declarada en programacion por el ajuste Fable-5 Coding Distilled.
- Entrada multimodal imagen-texto: el pipeline declarado es `image-text-to-text` y el paquete incluye proyector de vision; el autor indica que Basalt v0.8.0 y v0.10.0 cargan el modelo con `images=on`, pero no se ha ejecutado ninguna prueba de calidad con imagenes.
- Razonamiento y matematicas: no se documentan capacidades especificas ni resultados.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el campo de idiomas no esta informado.
- Modo de pensamiento (etiquetas think): no se menciona en la model card.
- Vision dinamica: el motor Basalt admite el arranque con `--vision dynamic`.

## Casos de uso

- Inferencia local de codigo en GPUs Blackwell: cargar el `.basalt` con `basalt.exe serve` permite usar un MoE de 35B con 3B activos en RTX de la serie 50, con un unico archivo de ~32,67 GiB que cabe en tarjetas de 48 GB o en configuraciones de 24-32 GB con margen ajustado.
- Asistencia de programacion en IDE o CLI: el ajuste Fable-5 Coding Distilled esta orientado a generacion y edicion de codigo; el modelo se serviria como endpoint local de Basalt y se consumiria desde extensiones o agentes de terminal.
- Analisis de capturas y diagramas tecnicos: con la vision activada (`--vision dynamic`) y el proyector incluido, puede recibir imagenes junto a texto, por ejemplo capturas de errores, diagramas de arquitectura o bocetos de interfaz, aunque la calidad visual no esta verificada.
- Evaluacion comparativa de motores de inferencia: util para equipos que quieran medir Basalt frente a llama.cpp u Ollama con un MoE de 35B, ya que este repositorio ofrece exactamente el mismo origen Q4_K_M en formato nativo de Basalt.
- Reproduccion de un pipeline multimodal Qwen4 en Blackwell: el paquete incluye PLE y proyector de vision, de modo que sirve como base para probar el flujo imagen-texto completo en el motor Basalt.
- Prototipado de cuantizacion y conversion de formatos: el repositorio documenta el comando de conversion (`--gguf`, `--compat-bf16`) y la necesidad de anadir PLE y vision, lo que lo convierte en referencia practica para convertir otros GGUF de Qwen4 a Basalt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que esta conversion no tiene evaluacion publicada de calidad ni de velocidad, y que no se ha ejecutado prueba de calidad con imagenes.

## Requisitos de hardware

- VRAM estimada: el archivo de pesos ocupa ~32,67 GiB; en inferencia hay que sumar cache KV y buffers de activaciones, por lo que se necesita una GPU con al menos 48 GB para operar con comodidad, o 32-40 GB con contexto reducido y cuantizacion de cache.
- GPUs recomendadas: NVIDIA Blackwell, es decir, RTX serie 50 (por ejemplo RTX 5090 de 32 GB) y GPUs de centro de datos Blackwell. El autor indica que el motor Basalt esta pensado para Blackwell; no se documenta soporte en A100 ni H100.
- GPU de consumo: si cabe en RTX 5090 de 32 GB, pero el margen es muy justo dado el tamano del archivo; tarjetas de 24 GB no son suficientes sin offloading a RAM.
- Opciones de despliegue: unicamente el motor Basalt (`bin/basalt.exe serve`, con `--vision dynamic`). No es compatible con llama.cpp, Ollama, vLLM ni TGI.
- Descarga: `hf download alecscash/Qwen4-35B-A3B-Fable-5-Coding-Distilled-Q4_K_M-Basalt Qwen4-35B-A3B-Fable-5-Coding-Distilled-Q4_K_M.basalt --local-dir models`.
- Latencia y throughput: no disponibles; no se ha publicado ninguna medicion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Observaciones |
|---|---|---|---|---|---|
| Este paquete (Qwen4-35B-A3B Fable-5 Q4_K_M Basalt) | 35B totales / ~3B activos | no disponible | `.basalt` | Apache 2.0 | Solo Basalt en Blackwell; vision incluida; sin benchmarks publicados |
| banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF | 35B totales / ~3B activos | no disponible | GGUF Q4_K_M | Apache 2.0 (heredada) | Modelo de origen; incluye drafter `blk.40`; sin PLE ni proyector de vision |
| Qwen/Qwen4-35B-A3B | 35B totales / ~3B activos | no disponible | safetensors | Apache 2.0 | Modelo base oficial, sin ajuste de codigo |

## Limitaciones y advertencias

- La model card advierte explicitamente de que este repositorio es una conversion de formato, no un nuevo ajuste fino; cualquier comportamiento del modelo proviene del GGUF de banyohavlusu23 y del Qwen4-35B-A3B base.
- No hay evaluacion publicada de calidad ni de velocidad de esta conversion, y no se ha probado la calidad de inferencia con imagenes.
- Compatibilidad restringida: no se carga en llama.cpp ni en Ollama, y esta orientado a GPUs Blackwell; en hardware no Blackwell el soporte no esta documentado.
- El drafter de decodificacion especulativa (`blk.40`) se descarto, por lo que se pierde esa aceleracion respecto al GGUF original.
- La tabla PLE y el proyector de vision no provienen del GGUF Fable-5, sino de un paquete Basalt de Qwen4-35B-A3B, lo que introduce una posible discrepancia respecto al ajuste original.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; se aplican los riesgos habituales de un modelo de lenguaje sin evaluacion publicada.
- Idiomas soportados: no informados; la ficha de Hugging Face deja el campo de idiomas vacio.
- Longitud de contexto: no informada; no se puede planificar el uso en conversaciones largas ni en repositorios extensos sin verificarla.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar la model card del modelo base Qwen4-35B-A3B y la del ajuste original para confirmar obligaciones de atribucion.
- Repositorio con muy baja adopcion (17 descargas, 1 like) y creado en diciembre de 2026; no hay senales de mantenimiento ni de soporte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alecscash/Qwen4-35B-A3B-Fable-5-Coding-Distilled-Q4_K_M-Basalt
- Modelo de origen (GGUF): https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor de inferencia Basalt: https://github.com/jesdga95/basalt
