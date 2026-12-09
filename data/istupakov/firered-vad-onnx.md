# istupakov/firered-vad-onnx

## Resumen

FireRed VAD en formato ONNX es una conversión del modelo de detección de actividad de voz (VAD) desarrollado por FireRedTeam, empaquetada por istupakov para su uso con la librería `onnx-asr`. El modelo detecta voz y canto en audio de 16 kHz, generando probabilidades de voz a intervalos de 10 ms, y está pensado para integrarse como etapa de segmentación previa en pipelines de reconocimiento automático de habla (ASR).

La relevancia de esta ficha radica en que el VAD es un componente crítico en cualquier sistema ASR en producción: permite recortar silencios, segmentar grabaciones largas y reducir el coste computacional del reconocimiento. Al distribuirse en ONNX con la normalización de características incluida en el propio modelo, se simplifica el despliegue en CPU sin dependencias de frameworks de aprendizaje profundo pesados.

Esta conversión concreta se publica bajo licencia Apache 2.0 y hereda del modelo base FireRedTeam/FireRedVAD. El repositorio no incluye información sobre arquitectura interna, número de parámetros ni composición del dataset de entrenamiento, por lo que esos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base FireRedVAD de FireRedTeam) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; procesa audio en ventanas solapadas con recorte de contexto |
| Tipos de cuantizacion | no disponible (distribucion en ONNX; el tag base_model:quantized sugiere cuantizacion del modelo base) |
| Idiomas soportados | no disponible (el VAD es independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base FireRedVAD en la documentacion proporcionada. La model card unicamente indica que el modelo procesa audio a 16 kHz, emite probabilidades de voz cada 10 ms y que las grabaciones largas se procesan en ventanas solapadas con recorte de contexto. La normalizacion de caracteristicas esta incluida dentro del propio grafo ONNX, lo que elimina la necesidad de preprocesado externo.

Tampoco se detallan el numero de tokens de audio empleados en el entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de ajuste fino supervisado o preferencias. El tag `base_model:quantized:FireRedTeam/FireRedVAD` sugiere que la conversion parte de una version cuantizada del modelo original, aunque no se especifica el esquema de cuantizacion.

## Capacidades

- Deteccion de actividad de voz en audio de 16 kHz con resolucion temporal de 10 ms.
- Deteccion de canto ademas de habla, segun la model card.
- Segmentacion de grabaciones largas mediante ventanas solapadas y recorte de contexto.
- Normalizacion de caracteristicas integrada en el modelo ONNX.
- Integracion directa con `onnx-asr` como etapa de VAD previa a un modelo ASR (por ejemplo, Parakeet TDT 0.6B v3).
- Ejecucion en CPU mediante ONNX Runtime, sin requerir GPU.
- API de segmentacion que devuelve intervalos de inicio y fin de voz.

## Casos de uso

- Preprocesado en pipelines ASR: usar el VAD para recortar silencios antes de pasar el audio a un modelo de reconocimiento como Parakeet, reduciendo el audio a procesar y el coste computacional.
- Segmentacion de reuniones y transcripciones largas: dividir grabaciones de horas en intervalos de voz para alimentar un ASR por segmentos y facilitar la alineacion temporal de la transcripcion.
- Deteccion de turnos de palabra en sistemas de diarizacion: identificar regiones con voz activa antes de aplicar un modelo de speaker diarization.
- Filtrado de audio en centros de contacto: descartar tramos silenciosos o ruido de fondo en grabaciones de llamadas antes de su analisis o almacenamiento.
- Procesamiento por lotes en servidores sin GPU: al ejecutarse en ONNX Runtime sobre CPU, permite segmentar grandes volumenes de audio en infraestructura sin aceleradores.
- Deteccion de contenido musical y cantado: gracias a su capacidad de detectar canto, puede emplearse para separar tramos hablados de tramos cantados en audio mixto.
- Control de calidad en captura de voz: verificar en tiempo de grabacion si hay actividad de voz suficiente antes de enviar el audio a un servicio de transcripcion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX orientado a CPU, no requiere GPU.
- GPU recomendadas: no aplica; el paquete `onnx-asr[cpu,hub]` esta pensado para ejecucion en CPU.
- Compatibilidad con GPU de consumo: no relevante para este componente.
- Opciones de despliegue: ONNX Runtime a traves de `onnx-asr` (extra `cpu`), integrable en Python.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Licencia | Contexto / resolucion | Disponibilidad |
|---|---|---|---|---|---|
| istupakov/firered-vad-onnx | VAD (FireRed) | ONNX | Apache 2.0 | 10 ms por frame, ventanas solapadas | Hugging Face |
| Silero VAD | VAD | ONNX / PyTorch | MIT | 30 ms por frame (aprox.) | Hugging Face / GitHub |
| WebRTC VAD | VAD clasico | C / bindings | BSD | 10/20/30 ms por frame | Repositorios WebRTC |

La comparacion cuantitativa de precision y latencia entre estos modelos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo base ni del proceso de conversion.
- El modelo puede producir falsos positivos en presencia de ruido con caracteristicas espectrales similares a la voz; no se aportan tasas de error.
- La deteccion esta disenada para audio a 16 kHz; otras frecuencias de muestreo requeriran remuestreo previo.
- No se especifican los idiomas cubiertos; aunque el VAD suele ser agnostico al idioma, no hay confirmacion en la model card.
- El repositorio figura con 0 descargas y 0 likes, y un tamano de 0.0 GB, lo que sugiere que la publicacion es muy reciente o que los pesos no estan reflejados en las metricas; conviene verificar los ficheros antes de depender de el en produccion.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base FireRedTeam/FireRedVAD por si impone condiciones adicionales.
- El tag `base_model:quantized` implica posibles perdidas de precision respecto al modelo original; no se cuantifica dicha degradacion.

## Enlaces

- Hugging Face: https://huggingface.co/istupakov/firered-vad-onnx
- Modelo base: https://huggingface.co/FireRedTeam/FireRedVAD
- Repositorio FireRedVAD: https://github.com/FireRedTeam/FireRedVAD
- Libreria onnx-asr: https://github.com/istupakov/onnx-asr
