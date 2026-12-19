# Anony-0x3f/opview-v2-30k

## Resumen

OpView es un modelo fundacional de EEG (electroencefalografía) de arquitectura multi-vista, desarrollado por investigadores de ShanghaiTech University y del Shanghai Advanced Research Institute (Chinese Academy of Sciences). Se presenta como un trabajo para ICLR 2027 bajo el título "Learning EEG Structure in Its Native Coordinates: Operator-Preconditioned Multi-View Pretraining". El modelo no procesa la señal en bruto de forma genérica: cada vista aplica un operador fijo y sin parámetros guiado por electrofisiología que proyecta la grabación a coordenadas nativas explícitas (forma de onda, dinámica temporal, potencia espectral, relaciones cruzadas entre canales y topografía espacial).

El release `opview-v2-30k` agrupa cinco codificadores preentrenados de forma independiente, cada uno con su propio objetivo auto-supervisado: reconstrucción enmascarada de forma de onda, predicción de cambio futuro, y autoencoders de frecuencia, relación y proyección espacial. Al no compartir parámetros ni pérdidas entre vistas, los objetivos no compiten entre sí y las vistas pueden combinarse mediante fusión calibrada de probabilidades (`R-cal`) o ampliarse de forma modular en la cabeza de lectura.

El conjunto suma 19,3 M de parámetros en inferencia (21,83 M en los checkpoints completos, que incluyen cabezas auxiliares solo de entrenamiento) y está pensado como extractor de características congelado o backbone para fine-tuning en tareas de decodificación EEG: cognitivas, interfaces cerebro-máquina (BCI), sueño y paradigmas clínicos de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multi-vista (5 codificadores independientes, dimensión oculta 192, 8 cabezas de atención) con operadores nativos fijos sin parámetros |
| Parametros totales | 21.830.720 (checkpoints completos); 19,3 M en inferencia |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de tokens; la ventana de entrada es configurable (4 s = 1.024 muestras a 256 Hz es compatible con las cinco vistas) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de señales EEG, no de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 0,1 GB) |

Desglose por vista:

| Vista | Objetivo | Parametros | Ancho de caracteristica | Pesos |
|---|---|---|---|---|
| Waveform | Reconstrucción enmascarada (25% de átomos de canal de 250 ms ocultos) | 4.428.519 | 32.768 | 17,7 MB |
| Dynamics | Predicción de cambio futuro | 4.359.792 | 32.768 | 17,5 MB |
| Frequency | Autoencoder (máscara 0%) | 3.739.789 | 8.192 | 15,0 MB |
| Relation | Autoencoder (máscara 0%) | 5.015.494 | 24.576 | 20,1 MB |
| Projective | Autoencoder (máscara 0%) | 4.287.126 | 8.192 | 17,2 MB |

## Arquitectura y entrenamiento

Cada vista de OpView es un transformer independiente con dimensión oculta 192 y 8 cabezas de atención, preentrenado con su propio objetivo auto-supervisado sobre grabaciones EEG. La innovación central es el uso de operadores nativos sin parámetros guiados por electrofisiología que transforman la señal bruta en representaciones explícitas e interpretables:

- **Waveform**: ventana dividida por su RMS visible, con parches de 1 s compuestos por micro-tokens de 125 ms; se oculta el 25% de los átomos de canal de 250 ms y se reconstruye el espectro blanqueado.
- **Dynamics**: nivel de señal más 8 diferencias de retardo causales (de 1 a 128 muestras) en tokens de 62,5 ms; predice el cambio futuro `x[t+h] − x[t]` para `h = 62,5, 125, 250` ms.
- **Frequency**: potencia logarítmica estandarizada en bins de 1 Hz hasta 75 Hz, con átomos de 1, 2 y 4 s; autoencoder de potencia logarítmica.
- **Relation**: forma logarítmica y escala logarítmica de espectros cruzados entre anclas sin referencia en 6 bandas; autoencoder de grafo espectral cruzado.
- **Projective**: proyector espacial de armónicos esféricos de grado 1 a 3 más RMS logarítmico en tokens de 62,5 ms; autoencoder topográfico espacial.

Las vistas Waveform, Dynamics, Relation y Projective incluyen cabezas auxiliares pequeñas solo de entrenamiento (retención de potencia de banda y slot auxiliar) que se almacenan en los checkpoints pero se excluyen en inferencia. El preprocesado de las grabaciones de preentrenamiento consistió en filtro paso banda de 0,1–75 Hz con notch de 50/60 Hz. El número total de tokens de entrenamiento y la composición exacta del dataset no están disponibles en la información proporcionada.

## Capacidades

- Extracción de características EEG en cinco vistas especializadas (forma de onda, dinámica, frecuencia, relación entre canales y proyección espacial).
- Soporte de sondeo lineal y ridge con el modelo congelado para tareas de decodificación.
- Fusión multi-vista de probabilidades calibradas por temperatura (`R-cal`) y fusión uniforme.
- Fine-tuning extremo a extremo como backbone preentrenado.
- Procesado de señales a 256 Hz con remuestreo polifásico interno para otras frecuencias de muestreo.
- Soporte de montajes estándar 10-20 / 10-05 mediante nombres de canal, y derivaciones bipolares mediante coordenadas `xyz` en la esfera de radio 0,085 m.
- Requisitos de montaje específicos por vista: Relation necesita al menos 3 canales y tablas de estadísticas para sus pares `(support, anchors)`; Projective necesita al menos 4 direcciones de canal distintas.
- No es un modelo generativo de texto: no dispone de tool calling, razonamiento en lenguaje natural ni capacidades multilingües.

## Casos de uso

- **Decodificación de interfaces cerebro-máquina (BCI)**: usar las cinco vistas como extractores congelados y entrenar un clasificador ridge o lineal sobre las características concatenadas para tareas de imaginación motora o potenciales evocados, aprovechando que las vistas cubren tanto dinámica temporal como topografía espacial.
- **Investigación en sueño**: extraer características de la vista Frequency y Relation sobre épocas de 4 s para clasificación de estadios de sueño, dado que la vista Frequency opera con bins de 1 Hz hasta 75 Hz y la vista Relation modela espectros cruzados entre canales.
- **Sondeo de representaciones en neurociencia**: usar el modelo congelado para analizar qué información codifica cada vista (amplitud, fase, relaciones entre sensores) y comparar objetivos auto-supervisados sin reentrenar, gracias a que las vistas no comparten parámetros.
- **Fusión multi-vista para clasificación robusta**: combinar las predicciones de las cinco vistas mediante `R-cal` en tareas con pocas muestras etiquetadas, donde la calibración de temperatura por vista reduce la varianza frente a un único codificador.
- **Fine-tuning para paradigmas clínicos de investigación**: adaptar el backbone completo a conjuntos etiquetados de detección de anomalías o eventos epilépticos en investigación, siempre fuera de uso clínico diagnóstico.
- **Procesado de grabaciones con montajes no estándar**: emplear la vista Projective con coordenadas `xyz` para derivaciones bipolares o montajes personalizados, y la vista Dynamics para señales con requisitos causales de tiempo real.
- **Evaluación comparativa de objetivos auto-supervisados**: replicar el protocolo de sondeo ridge y fusión (`scripts/evaluate_ridge_fusion.py`) para comparar el preentrenamiento multi-vista frente a baselines de un solo objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el conjunto completo de checkpoints ocupa 0,1 GB en disco y 21,83 M de parámetros; con precisión float32 la inferencia requiere del orden de 100 MB de pesos, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1–2 GB de VRAM es suficiente; no se requiere A100 ni H100 para inferencia. Para fine-tuning extremo a extremo con lotes grandes se recomienda una RTX 3090/4090 o superior, aunque el tamaño del modelo no lo exige.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (incluso integradas con soporte PyTorch).
- Opciones de despliegue: el modelo se distribuye como paquete Python `opview` con dependencias `hub` instalables desde el repositorio de GitHub; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de señales EEG.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. OpView se posiciona como modelo fundacional de EEG multi-vista, pero la ficha no incluye referencias a alternativas como LaBraM, EEGPT u otros modelos fundacionales de EEG, ni cifras comparativas de rendimiento.

## Limitaciones y advertencias

- **No es un dispositivo médico**: el modelo no ha sido validado ni aprobado para diagnóstico clínico, monitorización de pacientes ni decisiones de tratamiento. Su uso queda restringido a investigación.
- **Preprocesado obligatorio**: `model.features` no filtra ni re-referencia; las grabaciones deben pasar por un paso banda de 0,1–75 Hz con notch de 50/60 Hz para reproducir las condiciones de preentrenamiento.
- **Restricciones de ventana y montaje**: Waveform y Frequency exigen que `T` sea múltiplo de 256 muestras; Dynamics, múltiplo de 16 por encima de 128; Projective, múltiplo de 16; Relation requiere soportes de 1, 2 o 4 s. Relation necesita al menos 3 canales y tablas de estadísticas precalculadas para sus pares `(support, anchors)`; Projective necesita al menos 4 direcciones de canal distintas.
- **Dependencia del remuestreo**: el remuestreo interno a 256 Hz puede introducir efectos de borde si no se remuestrea la grabación continua antes de segmentar en épocas.
- **Idiomas y sesgos**: al operar sobre señales fisiológicas, no hay datos sobre sesgos demográficos, diferencias entre poblaciones o generalización fuera de los datasets de preentrenamiento, que no se detallan en la información disponible.
- **Riesgo de alucinación**: no aplica en el sentido de generación de texto, pero sí existe riesgo de sobreinterpretación de características en tareas fuera de la distribución de entrenamiento.
- **Licencia MIT**: permite uso comercial sin restricciones, pero la advertencia de no uso clínico debe respetarse en producción.
- **Madurez**: el repositorio tiene 49 descargas y 0 likes, y el trabajo está marcado como ICLR 2027; la validación por la comunidad es todavía muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Anony-0x3f/opview-v2-30k
- Repositorio de código: https://github.com/RedForestLonvor/OpView
- Paper: no disponible (referenciado como ICLR 2027 en la model card)
