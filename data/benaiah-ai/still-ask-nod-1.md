# benaiah-ai/still-ask-nod-1

## Resumen

Still Ask Nod-1 v0.3 es un modelo de decodificación de señales electroencefalográficas (EEG) orientado a interfaces cerebro-computadora (BCI), desarrollado por benaiah-ai. No es un modelo de lenguaje: es un codificador de senales neuronales afinado a partir de CBraMod (weighting666/CBraMod) para resolver una tarea concreta de decodificación de potenciales evocados P300 en paradigmas de selección de 36 opciones (matrices de deletreo tipo speller). El problema que aborda es la calibración por usuario: la mayoría de sistemas BCI P300 requieren sesiones largas de entrenamiento por persona, y este modelo busca funcionar con usuarios nuevos, electrodos secos y sin setup previo.

La relevancia actual del modelo está en su enfoque de evaluación: el autor publica resultados sobre cohortes externas (bi2014a, Noble 2024, Study N con personas con ELA, bigP3BCI Study Q, Study F, BCI-FIT) midiendo precisión de elección con y sin datos de calibración de tres minutos. Los números declarados muestran una brecha enorme entre condiciones: 52,6 % con electrodos secos y sin setup en población general frente a 93,3 % con gel y setup de tres minutos, y un desplome a 13 % en personas con ELA con electrodos secos y sin setup.

El repositorio es pequeno (0,2 GB), está en formato safetensors con pesos PyTorch y se distribuye bajo licencia Apache 2.0. No hay información sobre número de parámetros ni longitud de contexto en el sentido de modelos generativos; se trata de un modelo de clasificación sobre ventanas de EEG.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (fine-tune de CBraMod, codificador para EEG) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (opera sobre ventanas de epochs EEG, no sobre tokens de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de senal EEG, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria pytorch) |
| Tamano del repositorio | 0,2 GB |
| Modelo base | weighting666/CBraMod (fine-tune) |
| Tarea (pipeline) | other (decodificacion P300 / SSVEP) |
| Dataset de evaluacion | benaiah-ai/nod-eval |
| Tags | eeg, brain-computer-interface, bci, p300, ssvep, assistive-technology, accessibility, als, dry-electrodes, braindecode |

## Arquitectura y entrenamiento

El modelo parte de CBraMod, un codificador preentrenado para representaciones de EEG, y se afina para decodificación de P300 en paradigmas de selección entre 36 opciones. La model card no detalla la arquitectura interna del backbone, el número de parámetros ni la composición exacta del dataset de ajuste fino más allá de la referencia al conjunto de evaluación nod-eval. Tampoco se especifica el número de tokens o epochs de entrenamiento, ni si se emplearon técnicas de aumento de datos, regularización específica o entrenamiento multi-sujeto con validación cruzada por persona.

La innovación declarada no está en la arquitectura sino en el protocolo de evaluación: el autor separa condiciones por tipo de electrodo (seco frente a gel), por tiempo de calibración (sin setup, setup de tres minutos) y por población (usuarios generales frente a personas con ELA), y reporta métricas de precisión de elección a distintos números de flashes (@1, @3, @5) y AUC de flash único. También incluye una métrica de "minutos de setup por persona para alcanzar 90 % de precisión media", fijada en 2,0 minutos en el conjunto Noble 2024 con gel. No se documentan detalles sobre RLHF, DPO ni técnicas de decodificación especulativa, que no aplican a este dominio.

## Capacidades

- Decodificación de potenciales P300 para selección entre 36 opciones en paradigmas de deletreo (speller).
- Decodificación SSVEP para 12 objetivos (variante Still Ask Nod-1 SSVEP v0.2 reportada en el model-index).
- Funcionamiento con usuarios nuevos sin datos de calibración previos (configuración new_user).
- Soporte de electrodos secos y de gel, con métricas separadas para cada condición.
- Evaluación específica en población con esclerosis lateral amiotrófica (ELA).
- Métricas de precisión de elección a distinto número de repeticiones (@1, @3, @5) y AUC de flash único.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo generativo de texto.

## Casos de uso

- Deletreo asistencial para personas con ELA: el modelo decodifica selecciones P300 en una matriz de 36 opciones; los resultados declarados con gel y setup de tres minutos alcanzan 91,7 % a @5 en Study N, lo que lo hace candidato para comunicación aumentativa en entornos clínicos controlados.
- Comunicación con electrodos secos en domicilio: la configuración new_user_dry sobre bi2014a reporta 52,6 % a @3, útil para prototipos de bajo mantenimiento donde el usuario no puede desplazarse a un laboratorio, aunque la precisión exige confirmación por repeticiones.
- Investigación en BCI: sirve como línea base reproducible sobre el conjunto nod-eval para comparar estrategias de calibración, tipos de electrodo y poblaciones, gracias a la separación de configuraciones del model-index.
- Evaluación de paradigmas SSVEP: la variante SSVEP v0.2 permite probar decodificación de 12 objetivos con electrodos secos y 8 canales en usuarios nuevos, adecuada para estudios de usabilidad de interfaces de frecuencia.
- Triaje de viabilidad de calibración: la métrica "minutos de setup para alcanzar 90 %" permite a un equipo clínico estimar cuánto tiempo de grabación necesita un paciente antes de desplegar un speller, usando el modelo como referencia.
- Análisis retrospectivo de cohorts públicas: el modelo puede aplicarse sobre bigP3BCI Study Q, Study F o BCI-FIT para estudiar la transferibilidad entre sesiones y la degradación con electrodos secos, con AUC de flash único como métrica intermedia.
- Prototipado de accesibilidad en entornos de investigación: integración en pipelines basados en Braindecode para preprocesar EEG, extraer epochs y alimentar el codificador afinado, sin necesidad de infraestructura de GPU de gran escala dado el tamano del repositorio.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el conjunto benaiah-ai/nod-eval, tarea de decodificación de elección P300 con 36 opciones, media sobre personas retenidas y 3 semillas:

| Configuracion | Metrica | Valor |
|---|---|---|
| New user, no setup, dry (bi2014a, 16 personas) | Accuracy @3 (%) | 52,6 |
| 3-minute setup, gel (Noble 2024, 3 personas) | Accuracy @3 (%) | 93,3 |
| Personas con ELA, new user, dry (Study N, 3 personas) | Accuracy @5 (%) | 13,0 |
| Personas con ELA, new user, wet (Study N, 3 personas) | Accuracy @5 (%) | 91,7 |
| Personas con ELA, 3-minute setup, dry (Study N, 3 personas) | Accuracy @5 (%) | 34,3 |
| Personas con ELA, 3-minute setup, wet (Study N, 3 personas) | Accuracy @5 (%) | 100,0 |
| Setup to reach 90 % (Noble 2024, gel) | Minutos de setup por persona | 2,0 |
| EXT2 Study Q (gel, sin ELA), new user, no setup | Accuracy @5 (%) / AUC flash unico | 36,6 / 0,701 |
| EXT2 Study Q (gel, sin ELA), 3-minute setup | Accuracy @5 (%) / AUC flash unico | 64,0 / 0,802 |
| External Study F (gel, ELA), new user, no setup | Accuracy @5 (%) | 67,1 |
| External Study F (gel, ELA), 3-minute setup | Accuracy @5 (%) | 78,3 |
| External BCI-FIT (dry, ELA), new user, no setup | Accuracy @1 (%) | 19,2 |
| External BCI-FIT (dry, ELA), 3-minute setup | Accuracy @1 (%) | 39,1 |

No se han publicado en la información disponible resultados de benchmarks comparativos con otros modelos de decodificación EEG.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio pesa 0,2 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer con al menos 4 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna es suficiente; para entrenamiento o ajuste fino se recomienda al menos una RTX 3090/4090 o superior, aunque no se especifica el consumo real.
- Cabe en GPU consumer: sí, en cualquier GPU con 4-8 GB de VRAM; incluso es viable en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: PyTorch nativo y Braindecode para el preprocesado de EEG; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Still Ask Nod-1 v0.3 | Fine-tune de CBraMod para P300/SSVEP | no disponible | no aplica | Apache 2.0 | Hugging Face |
| CBraMod (weighting666/CBraMod) | Codificador EEG preentrenado | no disponible | no aplica | no disponible | Hugging Face |
| Modelos BCI P300 clasicos (LDA, xDAWN + Riemannian) | Pipelines de decodificacion | no aplica | no aplica | variable | Implementaciones en MOABB/Braindecode |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; el autor no publica una tabla comparativa frente a otros decodificadores.

## Limitaciones y advertencias

- Precisión muy baja en condiciones realistas de electrodos secos y sin setup: 52,6 % a @3 en población general y 13 % a @5 en personas con ELA, lo que limita su uso autónomo sin confirmación por repeticiones.
- Fuerte dependencia del tipo de electrodo y del tiempo de calibración: la diferencia entre gel y seco supera los 40 puntos porcentuales en varias configuraciones.
- Cohortes de evaluación pequenas en varios conjuntos (3 personas en Study N, 3 en Noble 2024), lo que reduce la robustez estadística de las medias reportadas.
- Resultados no verificados: el model-index marca todas las métricas como `verified: false`.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling, agentes ni razonamiento multi-paso; cualquier uso conversacional requiere un componente adicional.
- No hay información sobre sesgos por subpoblación más allá de la separación ELA/general, ni sobre rendimiento por edad, sexo o gravedad de la enfermedad.
- Riesgo de alucinación en sentido figurado: el decodificador puede producir selecciones incorrectas con alta confianza, especialmente en condiciones secas, sin que el modelo emita una señal de incertidumbre calibrada.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base CBraMod puede tener condiciones adicionales no detalladas en la información disponible; conviene revisar su licencia antes de un despliegue comercial.
- No se documentan restricciones de uso clínico ni certificaciones; no debe emplearse como dispositivo médico sin validación regulatoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/benaiah-ai/still-ask-nod-1
- Modelo base CBraMod: https://huggingface.co/weighting666/CBraMod
- Dataset de evaluación: https://huggingface.co/datasets/benaiah-ai/nod-eval
- Repositorio Braindecode (referencia de pipeline EEG): https://github.com/braindecode/braindecode
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios propios ni demos adicionales.
