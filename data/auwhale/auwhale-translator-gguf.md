# AuWhale/AuWhale-Translator-GGUF

## Resumen

AuWhale Translator (GGUF) es una version cuantizada del modelo de traduccion zhiyi-ime-translator-0.5B, desarrollado originalmente por zhiyi-ime y empaquetado en formato GGUF por el usuario AuWhale. Se trata de un modelo compacto de aproximadamente 381 millones de parametros en pesos completos (descrito como ~470M en la model card), construido sobre la arquitectura Qwen3 y especializado en la traduccion de candidatos de entrada de metodos de entrada (IME, del ingles input method editor) entre ingles y ruso.

Su relevancia radica en su tamano reducido y su empaquetado en GGUF con cuantizacion Q4_K_M (234 MB), lo que permite ejecutarlo en hardware muy modesto, incluso en CPU o GPU de gama baja, para tareas de traduccion integradas en flujos de escritura o sistemas de composicion de texto. El modelo se publica bajo licencia Apache 2.0, lo que facilita su uso comercial y su integracion en productos.

No obstante, se trata de un modelo de nicho con un proposito muy acotado (traduccion de candidatos IME) y con informacion tecnica limitada en la model card: no se detallan datos de entrenamiento, benchmarks ni composicion del dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer) |
| Parametros totales | 381.728.768 (segun metadatos del Hub); ~470M segun la model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | en, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3, segun indica la model card, y deriva del modelo zhiyi-ime/zhiyi-ime-translator-0.5B (denominado internamente zhiyi-mt-v5-1209). Se trata de un transformer de aproximadamente 381 millones de parametros en pesos completos, disenado especificamente para la traduccion de candidatos de entrada de metodos de entrada (IME) entre ingles y ruso.

La model card no proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO u otras. Tampoco se documentan innovaciones tecnicas destacables como decodificacion especulativa o atencion lineal. El unico detalle operativo relevante es el formato de prompt, que utiliza etiquetas de chat tipo ChatML (con marcadores de sistema, usuario y asistente) e instruye al modelo a traducir el candidato de entrada al idioma destino usando el contexto solo para desambiguar el significado y devolviendo unicamente la traduccion.

## Capacidades

- Traduccion de texto entre ingles y ruso, orientada especificamente a candidatos de metodos de entrada (IME).
- Uso de contexto para desambiguar el significado del candidato antes de traducir.
- Generacion de texto conversacional en el formato de chat ChatML.
- Soporte de instrucciones mediante prompt de sistema y de usuario.
- Capacidad multilingue limitada a los dos idiomas declarados: ingles y ruso.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Integracion en metodos de entrada (IME): el modelo traduce en tiempo real los candidatos de composicion de un IME entre ingles y ruso, aprovechando su tamano reducido (234 MB en Q4_K_M) para ejecutarse localmente sin latencia de red.
- Traduccion asistida en editores de texto: puede integrarse como plugin que traduce selecciones o candidatos de autocompletado en aplicaciones de escritura, con consumo de memoria minimo.
- Sistemas de teclado en dispositivos de recursos limitados: su huella de 234 MB permite desplegarlo en moviles, Raspberry Pi o portatiles sin GPU dedicada mediante llama.cpp u Ollama.
- Traduccion de campos de formulario o entradas cortas: el modelo esta disenado para textos breves (candidatos IME), por lo que encaja en la traduccion de etiquetas, titulos o campos de interfaz entre ingles y ruso.
- Prototipado rapido de pipelines de traduccion: al estar en GGUF y ser compatible con endpoints, sirve para validar flujos de traduccion en entornos de desarrollo con poca infraestructura.
- Traduccion offline en entornos aislados: al ser un modelo local y ligero, puede desplegarse en sistemas sin conexion a Internet donde se requiera traduccion basica en-ru o ru-en.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3-0,5 GB en cuantizacion Q4_K_M (archivo de 234 MB mas overhead de contexto y runtime).
- GPU recomendadas: cualquier GPU consumer con al menos 1 GB de VRAM es suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (GTX 1050, RTX 3060, RTX 4090, etc.), asi como en CPU y dispositivos embebidos.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; la model card indica compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| AuWhale Translator (GGUF) | ~381M (Q4_K_M, 234 MB) | no disponible | en, ru | Apache 2.0 | GGUF |
| zhiyi-ime/zhiyi-ime-translator-0.5B | ~0.5B | no disponible | en, ru | no disponible | no disponible |
| Modelos de traduccion tipo NLLB-200 distilled (600M) | ~600M | no disponible | multilingue (200 idiomas) | CC-BY-NC 4.0 | safetensors / GGUF |
| Helsinki-NLP opus-mt (en-ru) | ~70-300M | no disponible | en, ru | Apache 2.0 / MIT segun variante | safetensors |

La comparativa se limita a modelos de traduccion de tamano similar; no se dispone de datos de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Modelo de nicho disenado para traducir candidatos de IME; su rendimiento en textos largos o genericos no esta documentado.
- Solo soporta ingles y ruso; no hay capacidades multilingues mas alla de esos dos idiomas.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni evaluaciones de calidad de traduccion.
- La longitud de contexto no esta documentada, lo que limita el diseno de aplicaciones que requieran ventanas amplias.
- La discrepancia entre el numero de parametros del Hub (381.728.768) y la model card (~470M) debe tenerse en cuenta al planificar el despliegue.
- Aunque la licencia es Apache 2.0, la model card no detalla restricciones adicionales del modelo base; conviene verificar la licencia del modelo original zhiyi-ime/zhiyi-ime-translator-0.5B antes de uso comercial.
- El repo tiene pocas descargas (317) y ningun like, lo que sugiere una validacion comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/AuWhale/AuWhale-Translator-GGUF
- Modelo base: https://huggingface.co/zhiyi-ime/zhiyi-ime-translator-0.5B
