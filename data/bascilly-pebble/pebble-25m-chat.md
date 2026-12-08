# bascilly-pebble/Pebble-25M-Chat

## Resumen

Pebble-25M-Chat es un modelo de generacion de texto de pequeno tamano (24,49 millones de parametros) desarrollado por bascilly AI y distribuido en el repositorio espejo bascilly-pebble. Emplea una arquitectura hibrida que combina capas Mamba2 con capas de atencion en una proporcion 3:1, lo que lo situa en la familia de modelos de espacio de estados (SSM) con atencion puntual, una alternativa a los transformers puros que busca eficiencia en contextos largos y en inferencia secuencial.

El modelo esta afinado para conversacion (sufijo Chat) y se publica bajo licencia Apache 2.0, con pesos en formato safetensors y codigo personalizado (custom_code) necesario para cargar la arquitectura. Su tamano reducido lo hace apto para entornos con recursos muy limitados, prototipado rapido y experimentacion con arquitecturas hibridas.

La relevancia actual reside en su caracter de modelo miniatura que permite estudiar y desplegar una arquitectura Mamba2/attention sin grandes requisitos de hardware. No obstante, la informacion publica disponible es muy escasa: la model card es un espejo que remite al repositorio original y no detalla datos de entrenamiento, contexto maximo ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba2 + attention, proporcion 3:1 (Mamba2:Attention) |
| Parametros totales | 24.486.710 (24,49 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con custom_code |

## Arquitectura y entrenamiento

La arquitectura es una hibrida que intercala bloques Mamba2 y bloques de atencion en una proporcion 3:1, es decir, tres capas Mamba2 por cada capa de atencion. Mamba2 es un modelo de espacio de estados selectivo que ofrece complejidad lineal en la longitud de secuencia, mientras que las capas de atencion aportan capacidad de recuperacion exacta sobre el contexto. La combinacion busca un equilibrio entre eficiencia computacional y calidad en tareas que requieren atender a informacion distante. El repositorio requiere cargar codigo personalizado (custom_code) para instanciar el modelo, ya que la arquitectura no es nativa en transformers.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o SFT mas alla del sufijo Chat. La model card del repositorio espejo no incluye estos detalles y remite integramente al repositorio original de bascilly AI. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o variantes de atencion lineal mas alla del propio uso de Mamba2.

## Capacidades

- Generacion de texto conversacional en ingles, segun el pipeline declarado (text-generation).
- Razonamiento basico y continuacion de texto propio de un modelo de 24 M de parametros; la profundidad de razonamiento esta limitada por su escala.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles declarado; no se documentan otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Aprovechamiento de la arquitectura hibrida para secuencias largas, aunque la longitud de contexto efectiva no esta publicada.

## Casos de uso

- Prototipado de arquitecturas hibridas Mamba2/attention: util para investigadores que quieran validar pipelines de carga, entrenamiento e inferencia con custom_code antes de escalar a variantes mayores.
- Generacion de texto en dispositivos de borde: con 24,49 M de parametros, el modelo cabe en CPU y en microcontroladores o SBC con memoria limitada, permitiendo autocompletado o respuestas conversacionales sencillas sin GPU.
- Educacion y docencia: sirve como ejemplo didactico de modelo de espacio de estados con atencion intercalada, facil de inspeccionar por su reducido tamano.
- Pruebas de integracion en pipelines de generacion: adecuado para validar extremo a extremo un servicio de text-generation (API, colas, formateo) sin coste de GPU.
- Experimentos de cuantizacion y compresion: su tamano permite probar tecnicas de cuantizacion y medir su impacto en calidad con ciclos de iteracion rapidos.
- Generacion de texto asistida de baja latencia en entornos sin acelerador: al ser un modelo minimo, la latencia en CPU es baja y predecible, apto para demos interactivas o chatbots de juguete.
- Base para fine-tuning ligero: punto de partida para adaptaciones a dominios concretos en ingles con recursos de computo minimos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (24,49 M de parametros, aproximadamente 0,1 GB en pesos); con overhead de activaciones y contexto, el consumo es minimo.
- GPU recomendadas: cualquier GPU consumer moderna es sobredimensionada; funciona en CPU sin problema. GPU como RTX 4090, A100 o H100 no aportan ventaja significativa por el reducido tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e integrada, asi como en CPU.
- Opciones de despliegue: al requerir custom_code, la carga mediante transformers con trust_remote_code es la via documentada; la compatibilidad con vLLM, llama.cpp, Ollama o TGI no esta confirmada y probablemente requiera conversion o soporte especifico de la arquitectura Mamba2 hibrida.
- Latencia y throughput estimados: no disponibles; por el tamano, se espera latencia muy baja en CPU y throughput alto, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pebble-25M-Chat | 24,49 M | no disponible | Hibrida Mamba2 + attention (3:1) | Apache 2.0 | Hugging Face (espejo) |
| Modelos de ~25 M tipo GPT-2 small | ~124 M (referencia de escala superior) | 1024 tokens (tipico) | Transformer | MIT / varias | Amplia |
| Alternativas Mamba2 miniaturas | no disponible | no disponible | Mamba2 pura o hibrida | variable | variable |

No se dispone de datos de rendimiento comparativo ni de modelos directamente equivalentes en la informacion proporcionada; la comparativa se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- Escala muy reducida (24,49 M de parametros): la calidad de generacion y el razonamiento son limitados en comparacion con modelos de cientos de millones o miles de millones de parametros.
- Riesgo elevado de alucinacion y de respuestas incoherentes en conversaciones largas o complejas.
- Solo ingles declarado; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Longitud de contexto no documentada; no se debe asumir una ventana amplia pese a la arquitectura hibrida.
- Requiere cargar codigo personalizado (custom_code) con trust_remote_code, lo que implica revisar el codigo antes de ejecutarlo en produccion.
- Repositorio espejo: los pesos y la responsabilidad de mantenimiento pertenecen a bascilly AI; posibles desactualizaciones respecto al repositorio original.
- Sin datos publicados de benchmarks, sesgos o evaluaciones de seguridad; no recomendable para uso comercial critico sin evaluacion propia.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de documentacion sobre datos de entrenamiento impide verificar el origen y las restricciones de los mismos.

## Enlaces

- Hugging Face (espejo): https://huggingface.co/bascilly-pebble/Pebble-25M-Chat
- Repositorio original: https://huggingface.co/bascilly-ai/Pebble-25M-Chat
- Organizacion bascilly AI: https://huggingface.co/bascilly-ai
