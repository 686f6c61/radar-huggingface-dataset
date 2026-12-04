# fairfriend/proteus-stream-decoder

## Resumen

Proteus-stream-decoder es un sistema de decodificación de comandos mentales a partir de electroencefalografía (EEG) en streaming, presentado como envío final (submission 5) al Track 2 del NeurIPS 2026 EEG/EMG Foundation Challenge. No es una red neuronal única, sino un ensemble heterogéneo que combina 20 patch transformers (dos semillas por cada uno de los 10 modelos) con dos miembros lineales basados en geometría riemanniana (espacio tangente con retardo temporal y covarianza por regiones). El modelo clasifica ventanas de 4 segundos de EEG en tres comandos mentales: imaginería motora kinestésica, resta mental y generación de palabras.

El problema que resuelve es la decodificación causal en línea de señales cerebrales: el sistema predice cada ventana usando únicamente la ventana actual y las anteriores del mismo flujo, sin acceso al futuro. Esto lo hace adecuado para interfaces cerebro-computador (BCI) reales, donde la latencia y la causalidad son requisitos estrictos. La relevancia actual radica en su participación en un reto NeurIPS con conjunto de test sellado, donde obtiene 0.753 de balanced accuracy frente a 0.333 de azar.

El modelo es pequeño (cada red tiene aproximadamente 1.57M parámetros), se distribuye bajo licencia MIT y el repositorio pesa 0.1 GB. Está implementado en PyTorch y depende del kit de inicio del Challenge para su ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble: 20 patch transformers (2 semillas × 10 modelos) + 2 miembros lineales en espacio tangente riemanniano (retardo temporal de 5 bandas y covarianza por regiones) |
| Parametros totales | Aproximadamente 31.4M en las 20 redes (1.57M por red) más los parámetros de los miembros lineales (no cuantificados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de 4 s a 120 Hz (480 muestras × 41 canales); contexto acumulado del flujo de la sesión mediante estadísticas running |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (señales EEG, no texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`weights_0.pt`, `weights_1.pt` con `state_dicts` y `model_cfg`) y NumPy (`.npz` para los miembros lineales) |

## Arquitectura y entrenamiento

El componente neuronal son 20 patch transformers organizados en dos semillas de 10 modelos cada una. La entrada se alinea causalmente: se aplica z-score con las estadísticas running del flujo y blanqueamiento con la covarianza media running de las ventanas vistas hasta el momento (alineamiento euclídeo). Un tokenizador convolucional divide la ventana en parches de 100 ms con stride de 40 ms, usando convoluciones temporales paralelas de 100, 200 y 400 ms. El encoder tiene dos capas de 128 dimensiones e incluye una rama de características de sincronía de fase (bandas 4-8, 8-13 y 13-30 Hz) fusionada tardíamente y descartada con probabilidad 0.25 durante el entrenamiento. Se añadió aumento de datos con ruido gaussiano al 50% de la desviación típica de cada ventana.

Los miembros lineales son regresiones logísticas sobre vectores en espacio tangente de covarianzas recentradas causalmente. El miembro de retardo temporal (5 bandas, 1-45 Hz, más media y pendiente por canal) pondera 0.75 de la mitad lineal; el de covarianza por regiones pondera 0.25. La mezcla final es 0.4 redes y 0.6 lineales. Sobre la mezcla se aplica un debiasing online de la clase prior dividiendo por la media running de predicciones del flujo (prior de 5 ventanas uniformes), y un self-training de prototipos que desplaza las puntuaciones de cada miembro lineal según la diferencia entre las medias de clase etiquetadas suavemente del flujo y las medias de entrenamiento.

El entrenamiento usó los diez participantes públicos del dataset PROTEUS BCI Bordeaux (NEMAR nm000290): 10 participantes, 14 sesiones, 2,655 ventanas y 41 canales EEG (sistema 10-10). Las redes se entrenaron con un esquema de 10 folds agrupados por participante, con early stopping sobre los participantes retenidos de cada fold; los miembros lineales se ajustaron sobre todas las ventanas públicas.

## Capacidades

- Clasificación de comandos mentales en tres clases (imaginería motora kinestésica, resta mental, generación de palabras) a partir de ventanas EEG de 4 segundos.
- Decodificación causal en streaming: predice cada ventana antes de ver la siguiente, con estadísticas running actualizadas ventana a ventana.
- Alineamiento euclídeo causal y recentrado de covarianzas para robustez ante cambios de sesión y participante.
- Debiasing online de la clase prior y self-training de prototipos dentro de cada flujo.
- Extracción de características de sincronía de fase en bandas 4-8, 8-13 y 13-30 Hz.
- Procesamiento de señales multicanal (41 canales) con tokenización temporal multi-escala.
- No soporta tool calling, agentes, generación de texto, visión, audio ni capacidades multilingües; es un modelo específico de decodificación EEG.

## Casos de uso

- Interfaces cerebro-computador en tiempo real: el modelo procesa ventanas de 4 segundos en orden de grabación y predice antes de recibir la siguiente, lo que permite integrarlo en bucles BCI con latencia acotada para control de cursor o selección de comandos.
- Rehabilitación neurofuncional: decodificar imaginería motora kinestésica en pacientes para accionar dispositivos de asistencia, aprovechando el alineamiento causal que compensa la variabilidad entre sesiones.
- Investigación en neurociencia cognitiva: clasificar estados mentales (resta mental, generación de palabras) en experimentos con múltiples participantes y sesiones, usando el ensemble para obtener probabilidades calibradas por flujo.
- Prototipado de pipelines BCI en Codabench: el paquete implementa la interfaz `Solver` del Challenge, por lo que sirve como referencia reproducible para comparar nuevos decodificadores en el mismo conjunto de test.
- Sistemas de neurofeedback: el debiasing online de la clase prior y el self-training de prototipos permiten adaptar las predicciones a la deriva del flujo dentro de una sesión, útil para ajustar la retroalimentación al participante.
- Evaluación de técnicas riemannianas: los miembros lineales en espacio tangente (retardo temporal de 5 bandas y covarianza por regiones) pueden reutilizarse como baseline ligero en estudios que comparen enfoques geométricos frente a redes profundas.
- Docencia y reproducción de resultados: el repositorio incluye scripts de verificación y replay local, lo que facilita reproducir el envío sin depender del scorer de Codabench.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente; rankings provisionales hasta la auditoría de reproducibilidad del Challenge):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Decodificacion de comandos mentales EEG en streaming (3 clases) | PROTEUS BCI Bordeaux, NeurIPS 2026 EEG/EMG Foundation Challenge Track 2 (test sellado) | Balanced accuracy (media sobre celdas participante/sesion/contexto) | 0.753 |

El azar para tres clases es 0.333. El autor documenta la progresión de envíos: submission 1 con 0.687, submission 2 con 0.701, submission 3 con 0.752, submission 4 con 0.753 y submission 5 (este modelo) con 0.753.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 20 redes de aproximadamente 1.57M parámetros y dos miembros lineales, el conjunto es muy ligero y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte PyTorch (por ejemplo, RTX 3060, RTX 4090, A100, H100); no se requiere hardware de gama alta.
- Cabe en GPU consumer: sí, con margen amplio; el repositorio completo pesa 0.1 GB.
- Opciones de despliegue: PyTorch nativo mediante `submission.py` y la interfaz `Solver` del kit del Challenge; replay local del start kit; scripts de verificación del repositorio GitHub (`verify_submission.py`, `ingest_replay.py`). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El autor menciona un resultado relacionado en el dataset Dreyer2023 (clasificación binaria de imaginería motora izquierda/derecha) que no forma parte de este repositorio, pero no se aportan cifras ni detalles que permitan una comparación rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| proteus-stream-decoder | ~31.4M (20 redes) + lineales | Ventana de 4 s (480 muestras × 41 canales) | 0.753 balanced accuracy (3 clases, test sellado) | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El resultado de 0.753 balanced accuracy está declarado por el autor y marcado como no verificado; los rankings del Challenge son provisionales hasta la auditoría de reproducibilidad.
- El modelo está entrenado exclusivamente con los diez participantes públicos del dataset PROTEUS BCI Bordeaux; su generalización a otros participantes, equipos EEG o paradigmas experimentales no está demostrada.
- Depende de un preprocesamiento específico del Challenge (ventana de 4 s a 120 Hz, 41 canales, inicio 1 s tras la señal) y del kit de inicio para su ejecución; fuera de ese entorno requiere adaptación.
- No incluye datos EEG en el repositorio; solo pesos y estadísticas agregadas. La reproducibilidad completa depende del dataset externo (NEMAR nm000290, CC-BY-4.0).
- Es un modelo de clasificación de señales, no un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no tiene capacidades multilingües.
- Riesgo de sobreajuste a las sesiones y participantes públicos, mitigado parcialmente por el esquema de folds agrupados por participante, pero no cuantificado de forma independiente.
- No se documentan análisis de sesgos demográficos ni de equidad entre participantes.
- La licencia MIT permite uso comercial, pero el uso clínico o diagnóstico requiere validación regulatoria adicional que no se aborda en la model card.
- No se publican estimaciones de latencia ni throughput en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fairfriend/proteus-stream-decoder
- Repositorio GitHub (código, pipeline y resultados): https://github.com/fairfriend92/eeg-decoding
- Resultados interactivos: https://fairfriend92.github.io/eeg-decoding/
- Dataset PROTEUS BCI Bordeaux en NEMAR: https://nemar.org/dataset/nm000290
- DOI del dataset: https://doi.org/10.82901/nemar.nm000290
