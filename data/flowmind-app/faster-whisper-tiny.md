# flowmind-app/faster-whisper-tiny

## Resumen

`flowmind-app/faster-whisper-tiny` es un espejo (mirror) del repositorio `Systran/faster-whisper-tiny`, que a su vez es la conversion del modelo `openai/whisper-tiny` al formato de CTranslate2. El autor, FlowMind, lo aloja con el objetivo de eliminar la dependencia de repositorios de terceros en su aplicacion, manteniendo los ficheros sin modificar y la licencia original (MIT). No se trata, por tanto, de un modelo entrenado por FlowMind, sino de una copia de infraestructura.

El modelo subyacente es Whisper tiny, un modelo de reconocimiento automatico del habla (ASR) de OpenAI basado en una arquitectura transformer encoder-decoder, con aproximadamente 39 millones de parametros. Esta version concreta esta convertida a CTranslate2 con cuantizacion FP16, lo que permite una inferencia mas rapida y con menor huella de memoria que la version original en PyTorch, especialmente en CPU.

Su relevancia es practica: sirve como motor de deteccion de idioma (language identification, engine model id `langid`) dentro de la aplicacion FlowMind, orientado a ingles y lenguas de la India. Es un componente ligero y de bajo coste computacional, adecuado para entornos con recursos limitados o para tareas auxiliares dentro de pipelines de audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper tiny de OpenAI), convertido a CTranslate2 |
| Parametros totales | ~39 millones (modelo Whisper tiny original) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 segundos por segmento, segun el modelo Whisper original) |
| Tipos de cuantizacion | FP16 (pesos guardados en FP16); el tipo puede cambiarse al cargar mediante la opcion `compute_type` de CTranslate2 |
| Idiomas soportados | no disponible en la informacion proporcionada; el autor indica uso como detector de ingles y lenguas de la India |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo es una conversion de `openai/whisper-tiny` a CTranslate2, realizada con el comando `ct2-transformers-converter` y cuantizacion `float16`. La arquitectura subyacente es la de Whisper tiny: un transformer encoder-decoder entrenado por OpenAI para transcripcion y traduccion de voz, con aproximadamente 39 millones de parametros. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; esos datos corresponden a la model card original de OpenAI, no incluida aqui.

La innovacion tecnica relevante no esta en el entrenamiento, sino en el formato: CTranslate2 aplica optimizaciones de inferencia (fusión de operaciones, cuantizacion y gestion eficiente de memoria) que reducen la latencia y el consumo de recursos frente a la implementacion en PyTorch, especialmente en CPU. FlowMind no ha modificado los ficheros; unicamente replica el repositorio de Systran en la revision `d90ca5fe260221311c53c58e660288d3deb8d356`.

## Capacidades

- Reconocimiento automatico del habla (ASR): transcripcion de audio a texto mediante la API de `faster-whisper`.
- Deteccion de idioma: uso declarado por FlowMind como motor `langid` para ingles y lenguas de la India.
- Segmentacion temporal: la API devuelve marcas de inicio y fin por segmento (`segment.start`, `segment.end`).
- Ejecucion en CPU y GPU mediante CTranslate2, con control del tipo de computo al cargar el modelo.
- Integracion con proyectos basados en CTranslate2, incluido `faster-whisper`.
- Capacidades multilingues: no disponibles en detalle en la informacion proporcionada.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision ni audio mas alla del ASR.

## Casos de uso

- Deteccion de idioma en pipelines de audio: integrado como motor `langid` para clasificar el idioma de una entrada de voz antes de enrutarla a un modelo ASR mayor, gracias a su bajo coste computacional.
- Transcripcion ligera en dispositivos con recursos limitados: al ser Whisper tiny en CTranslate2 FP16, puede ejecutarse en CPU o GPUs de gama baja para transcribir notas de voz o audios cortos.
- Preprocesado en aplicaciones moviles o de escritorio: la huella de memoria reducida permite empaquetar el modelo en aplicaciones cliente sin depender de servicios en la nube.
- Prototipado rapido de funcionalidades de voz: util para validar pipelines de ASR antes de escalar a modelos Whisper de mayor tamano (small, medium, large).
- Filtrado y enrutamiento de audio en sistemas de atencion al cliente: detectar el idioma de la llamada para dirigirla al agente o modelo adecuado.
- Generacion de subtitulos preliminares: transcripcion con marcas temporales por segmento para subtitulado basico o indexacion de contenido audiovisual.
- Como dependencia interna en la app FlowMind: el proposito declarado del repositorio es evitar la dependencia de repositorios de terceros, garantizando disponibilidad y reproducibilidad del componente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: muy baja; con ~39 millones de parametros en FP16, el modelo ocupa del orden de decenas de MB en memoria (el repositorio completo pesa 0,1 GB). Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte CUDA, incluidas GTX 1060, RTX 2060, RTX 3060, RTX 4090; tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas e incluso en sistemas integrados.
- Opciones de despliegue: `faster-whisper` (API `WhisperModel`), CTranslate2 directamente, y cualquier proyecto basado en CTranslate2. No esta pensado para vLLM, llama.cpp, Ollama ni TGI, que no soportan este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware y del tipo de computo (`compute_type`) seleccionado.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto de audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flowmind-app/faster-whisper-tiny | ~39 M | CTranslate2 (FP16) | 30 s por segmento (Whisper original) | MIT | Hugging Face (mirror) |
| Systran/faster-whisper-tiny | ~39 M | CTranslate2 (FP16) | 30 s por segmento | MIT | Hugging Face |
| openai/whisper-tiny | ~39 M | PyTorch (safetensors/bin) | 30 s por segmento | MIT | Hugging Face |
| openai/whisper-base | ~74 M | PyTorch | 30 s por segmento | MIT | Hugging Face |

Las diferencias entre las tres primeras filas son de formato y empaquetado, no de capacidades: el modelo es el mismo. Whisper base ofrece mayor precision a costa de mas parametros y recursos.

## Limitaciones y advertencias

- No es un modelo original: es una copia sin modificar de `Systran/faster-whisper-tiny`; cualquier limitacion del modelo Whisper tiny original aplica aqui.
- Whisper tiny es el modelo mas pequeno de la familia Whisper y presenta menor precision que los modelos base, small, medium y large, especialmente en audio con ruido o acentos marcados.
- Riesgo de alucinacion en transcripcion: los modelos Whisper pueden generar texto no presente en el audio en segmentos silenciosos o ruidosos.
- Idiomas: la informacion disponible no detalla la cobertura completa; el uso declarado se limita a ingles y lenguas de la India como detector de idioma.
- Formato propietario de CTranslate2: no es compatible con ecosistemas como llama.cpp, vLLM u Ollama, lo que limita las opciones de despliegue.
- Licencia MIT: permite uso comercial, pero conviene conservar el aviso de copyright y verificar la licencia del modelo original de OpenAI.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni validacion externa.
- La fecha de creacion indicada (2026-12-11) es futura respecto a la redaccion habitual de fichas; conviene verificar la integridad del repositorio antes de usarlo en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/flowmind-app/faster-whisper-tiny
- Repositorio fuente en Hugging Face: https://huggingface.co/Systran/faster-whisper-tiny
- Modelo original de OpenAI: https://huggingface.co/openai/whisper-tiny
- Proyecto faster-whisper: https://github.com/systran/faster-whisper
- CTranslate2: https://github.com/OpenNMT/CTranslate2
- Documentacion de cuantizacion de CTranslate2: https://opennmt.net/CTranslate2/quantization.html
