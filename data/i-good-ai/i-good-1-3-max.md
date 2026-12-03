# i-good-ai/I.Good-1.3-max

## Resumen

I.Good-1.3-max es un modelo de lenguaje de muy pequeno tamano (SLM, *small language model*) desarrollado por i-good-ai y orientado exclusivamente al idioma ruso. Se trata de un transformer entrenado desde cero —sin pesos preentrenados de terceros— con 25.764.480 parametros, 11 capas, dimension oculta de 384 y 6 cabezas de atencion. Su tokenizador es un BPE con un vocabulario de 16.000 tokens y su ventana de contexto es de 1024 tokens.

El modelo se publica bajo licencia Apache 2.0 y se distribuye principalmente en formato GGUF F16 (62,1 MB), verificado en KoboldCpp 1.123.1, lo que lo hace ejecutable en practicamente cualquier equipo. El autor es explicito sobre sus limitaciones: el modelo "a veces responde", pero en la mayoria de los casos produce continuaciones de texto simples; no sabe programar, no sirve para uso medico y no debe emplearse como asistente.

Su relevancia es, por tanto, la de un experimento reproducible de entrenamiento desde cero a escala minima (200M+ tokens de dialogos rusos, 7.000 pasos), util como referencia pedagogica o como base para experimentacion con tokenizadores y plantillas de chat en ruso, no como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (11 capas, hidden 384, 6 cabezas) |
| Parametros totales | 25.764.480 (segun model card); 32.055.936 segun safetensors del repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | F16 (unico archivo publicado: GGUF F16) |
| Idiomas soportados | Ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (F16, 62,1 MB); pesos originales en el repo de Hugging Face |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 11 capas con dimension oculta de 384 y 6 cabezas de atencion, entrenado desde cero sin inicializacion a partir de pesos de terceros. El tokenizador es un BPE con vocabulario de 16.000 tokens y la longitud de contexto maxima es de 1024 tokens. El entrenamiento alcanzo el paso 7.000 sobre un corpus de dialogos en ruso que, segun el autor, supera los 200 millones de tokens.

La model card no documenta el uso de RLHF, DPO ni tecnicas de alineacion; tampoco detalla la composicion exacta del dataset mas alla de "dialogos rusos". Una innovacion practica destacable es el tratamiento de los tokens especiales `<|user|>` y `<|assistant|>` como `USER_DEFINED` en el GGUF, lo que segun el autor corrigio un problema previo por el que el modelo generaba caracteres latinos al inferir con ese formato. La plantilla de prompt es `<|user|>...<|assistant|>` y los tokens de parada son `<|endoftext|>` y `<|user|>`.

## Capacidades

- Generacion de texto en ruso: continuaciones de frases y parrafos coherentes a nivel local.
- Dialogo basico: con la plantilla `<|user|>`/`<|assistant|>` puede producir respuestas relacionadas con el tema, de forma intermitente.
- Coherencia oracional limitada: el autor afirma que "a veces" acierta con el tema y encadena frases y oraciones relacionadas.
- Sin soporte de tool calling ni function calling.
- Sin soporte de agentes ni razonamiento multi-paso.
- Sin capacidades de codigo, matematicas, vision ni audio (explicitamente negadas por el autor).
- Sin capacidades multilingues: solo ruso.
- Sin modo de razonamiento ni etiquetas think.

## Casos de uso

- Experimentacion educativa con entrenamiento desde cero: sirve para estudiar el comportamiento de un transformer de ~25M parametros entrenado con 200M+ tokens, comparando curvas de perdida y calidad de generacion a lo largo de los pasos.
- Pruebas de tokenizadores BPE en ruso: su vocabulario de 16k tokens permite evaluar segmentaciones y comparar con tokenizadores mayores en corpus rusos pequenos.
- Validacion de plantillas de chat y tokens especiales en GGUF: util para verificar como KoboldCpp y llama.cpp manejan tokens `USER_DEFINED` en modelos minimos.
- Prototipado de pipelines de inferencia local: con 62,1 MB en F16, permite probar integraciones con KoboldCpp o llama.cpp en hardware muy limitado antes de escalar a modelos mayores.
- Generacion de texto de relleno o continuaciones en demostraciones: para tests de UI o de latencia donde no se requiere calidad real.
- Base para fine-tuning didactico: al ser Apache 2.0 y entrenado desde cero, puede usarse como punto de partida en cursos o talleres sobre ajuste fino de SLM en ruso.
- No es adecuado para atencion al cliente, generacion de codigo en produccion, tareas medicas ni asistencia automatizada, tal como advierte el propio autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en F16 (62,1 MB de pesos mas overhead de contexto y runtime); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se requiere GPU; cualquier iGPU o CPU moderna es suficiente. Funciona en CPU sin problemas.
- Cabe en GPU consumer: si, en cualquier modelo (GTX 1050, RTX 3060, etc.) e incluso en dispositivos de baja potencia.
- Opciones de despliegue: KoboldCpp 1.123.1 (verificado por el autor), llama.cpp por compatibilidad GGUF, y Transformers con `AutoModelForCausalLM` en float32.
- Latencia y throughput: no disponibles de forma oficial; por el tamano (25M parametros) se espera generacion en tiempo real incluso en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| I.Good-1.3-max | 25,76M | 1024 | Ruso | Apache 2.0 | GGUF F16 en HF |
| Modelos SLM rusos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Calidad de generacion muy baja: el autor reconoce que en la mayoria de los casos el modelo produce continuaciones de texto simples y solo "a veces" responde de forma coherente.
- No apto como asistente: la model card indica explicitamente que no debe usarse como asistente.
- Sin capacidades de codigo ni medicas: el autor lo declara fuera de alcance.
- Contexto muy corto: 1024 tokens, insuficiente para conversaciones multi-turno o documentos largos.
- Un solo idioma: ruso; no hay soporte documentado de castellano ni de otros idiomas.
- Riesgo alto de alucinacion y de deriva tematica por el entrenamiento limitado (7.000 pasos, 200M+ tokens).
- Discrepancia en el recuento de parametros: la model card indica 25.764.480, mientras que los safetensors del repo suman 32.055.936; conviene verificar antes de integrar.
- Licencia Apache 2.0 permite uso comercial, pero el autor advierte "no esperes milagros"; no hay garantia de calidad para produccion.
- Sin datos de sesgos, evaluaciones de seguridad ni filtros de contenido documentados.

## Enlaces

- Hugging Face: https://huggingface.co/i-good-ai/I.Good-1.3-max
- Repositorio referenciado en el codigo de ejemplo: https://huggingface.co/MatUserMTV/I.Good-1.3-max (referencia del autor, puede no coincidir con el ID publicado)
- KoboldCpp: https://github.com/LostRuins/koboldcpp
- llama.cpp: https://github.com/ggml-org/llama.cpp
