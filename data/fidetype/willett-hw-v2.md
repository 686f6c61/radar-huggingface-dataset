# fidetype/willett-hw-v2

## Resumen

willett-hw-v2 es un decodificador de escritura a mano para interfaces cerebro-computador (BCI) intracorticales, desarrollado por el proyecto fidetype (autor: zhangzibo). El modelo recibe cruces de umbral de dos arrays Utah de 96 electrodos (192 canales, bins de 10 ms) y produce log-probabilidades CTC con forma (T, 98), es decir, una distribución de probabilidad por carácter cada 10 ms. No es un modelo de lenguaje generativo al uso: es un modelo discriminativo de secuencia entrenado específicamente sobre datos de escritura intentada de un participante humano.

Su relevancia radica en que es la primera implementación abierta y reproducible de un decodificador de escritura intracortical con runtime en NumPy puro, sin dependencias de frameworks pesados, y con un mecanismo de "trust guard" que decide entre ofrecer candidatos o abstenerse (OFFER/WITHHOLD). El modelo se distribuye como software de investigación, no como dispositivo médico, y está entrenado exclusivamente con las 10 sesiones del dataset público de Willett et al. 2021 (participante T5).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de convolución temporal causal con salida CTC (código propio, runtime NumPy) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada por frames de 10 ms; secuencia variable) |
| Tipos de cuantizacion | No aplica (pesos en arrays NumPy, no cuantización de LLM) |
| Idiomas soportados | Inglés (en) |
| Licencia | CC0-1.0 para pesos y guards; CC BY 2.0 FR para el fichero de modelo de lenguaje de 6-gramas |
| Formato de pesos | NumPy `.npz` (sin pickle), 34.369.716 bytes |

## Arquitectura y entrenamiento

El modelo es una red de convolución temporal causal con cabeza de salida CTC. Procesa secuencias de cruces de umbral (192 canales, bins de 10 ms) y emite log-probabilidades CTC de dimensión (T, 98), donde el vocabulario cubre letras, espacio y los signos `. , ' ?`. La inferencia se ejecuta en NumPy puro, sin frameworks de deep learning, lo que facilita la auditoría y el despliegue en entornos de investigación.

El entrenamiento se realizó con inicialización aleatoria, learning rate 5e-4 y 6.000 pasos, sobre 781 frases (506,0 minutos de escritura) del dataset de Willett et al. 2021 (participante T5, 10 sesiones). La validación usó un bloque por sesión (106 frases) y el test el último bloque de cada sesión (80 frases, 3.448 caracteres). El checkpoint final es el mejor de 10 checkpoints almacenados de 5 semillas, seleccionado por tasa de error de carácter en validación, sin usar datos de test para esa elección. El modelo mantiene valores de normalización fijos para cada una de las 10 sesiones del dataset.

## Capacidades

- Decodificación de escritura intentada a partir de registros intracorticales (192 canales, bins de 10 ms).
- Salida de log-probabilidades CTC por frame, apta para readout greedy o con modelo de lenguaje.
- Readout greedy sin modelo de lenguaje (`m.text(stream)`).
- Readout opcional con modelo de lenguaje de 6-gramas de caracteres (`readout="lm"`), entrenado con Tatoeba y con las frases del dataset de Willett eliminadas.
- Trust guard con puertas de oferta (offer gates) activadas por defecto, que devuelve OFFER o WITHHOLD y nunca compromete un texto de forma autónoma.
- Verificación de integridad de ficheros (tamaño y SHA-256) contra el manifiesto del paquete en la carga.
- Soporte multilingüe: no disponible (solo inglés).
- Tool calling / function calling: no aplica.
- Capacidades de agente o razonamiento multi-paso: no aplica.
- Visión, audio, modo thinking: no aplica.

## Casos de uso

- Investigación en decodificadores BCI: el modelo sirve como línea base reproducible sobre el dataset público de Willett et al. 2021 para comparar recetas de entrenamiento, arquitecturas CTC y readouts con modelo de lenguaje.
- Evaluación de capas de confianza (trust layers): los guards OFFER/WITHHOLD permiten estudiar umbrales de abstención y calibración con 106 frases de validación, aunque el propio autor advierte que son insuficientes para certificar un umbral de commit (se requieren ~120 o más).
- Demostraciones del toolkit Fidetype: carga en una línea con `fidetype.pretrained.load` y ejecución de `decode`, `text` y `guard` para validar la instalación y el pipeline completo.
- Auditoría de integridad de pesos: el loader comprueba tamaño y SHA-256 de cada fichero contra el manifiesto, útil en pipelines de investigación que requieren reproducibilidad estricta.
- Estudio de readouts con modelo de lenguaje: comparar el readout greedy (CER 0,1798) frente al readout con 6-gramas (CER 0,0821 con puerta, 0,0780 sin puerta) para analizar el impacto del modelo de lenguaje en la decodificación.
- Análisis de robustez ante entradas sin señal: las offer gates permiten medir la tasa de ofertas sobre entradas con frames barajados (0 de 300 con gates activadas) frente a entradas reales.
- Prototipado de pipelines de decodificación en entornos sin GPU: al ejecutarse en NumPy puro, el modelo puede correr en CPU para pruebas y validaciones.

## Benchmarks y rendimiento

Resultados sobre los bloques de test (80 frases, 3.448 caracteres):

| Medida | Valor |
|---|---|
| Tasa de error de carácter (greedy, sin modelo de lenguaje) | 0,1798 |
| Versión 1 del modelo, mismo split | 0,3051 |
| Readout con modelo de lenguaje, con puerta de no-señal | 0,0821 (3 de 80 entradas detenidas, contadas como texto vacío) |
| Readout con modelo de lenguaje, sin puerta | 0,0780 |
| Tasa de error de carácter en validación (106 frases) | 0,1363 |

El decodificador en tiempo real publicado por Willett et al. 2021 obtiene mejores resultados, pero usa otra receta. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; los pesos ocupan 34.369.716 bytes (~34 MB) en arrays NumPy, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: no disponible; el runtime es NumPy puro y no requiere GPU.
- Cabe en consumer GPU: sí, en cualquier GPU con al menos ~34 MB de memoria libre; también en CPU.
- Opciones de despliegue: paquete `fidetype` 0.2 o superior con `huggingface_hub` para descarga; runtime NumPy propio. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| willett-hw-v2 | CTC sobre CNN temporal causal | 192 canales, bins 10 ms | No disponible | CER greedy 0,1798; CER con LM 0,0821 | CC0-1.0 (pesos) + CC BY 2.0 FR (LM) | Hugging Face, paquete fidetype |
| Willett et al. 2021 (decodificador publicado) | Decodificador en tiempo real | Datos intracorticales | No disponible | Mejor que willett-hw-v2 según el autor | No disponible en la información | Publicación Nature 593 |
| Versión 1 de willett-hw-v2 | CTC sobre CNN temporal causal | 192 canales, bins 10 ms | No disponible | CER greedy 0,3051 en el mismo split | No disponible en la información | No disponible en la información |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Software de investigación: no es un dispositivo médico y no debe usarse para diagnóstico, tratamiento ni ninguna decisión clínica o de seguridad.
- No debe usarse para hablar o escribir por una persona.
- Entrenado solo con las 10 sesiones del dataset de Willett et al. 2021 (participante T5); el modelo mantiene normalizaciones fijas por sesión y no generaliza a otras sesiones o participantes.
- Los guards OFFER/WITHHOLD nunca comprometen un texto en esta versión; el usuario siempre elige. Las 106 frases de validación son insuficientes para certificar un umbral de commit (se necesitan ~120 o más).
- Las offer gates están activadas por defecto y deben mantenerse: sin ellas, los guards ofrecen candidatos sobre entradas barajadas con la misma frecuencia que sobre entradas reales. Con ellas, se ofreció en 0 de 300 entradas con frames barajados.
- `m.guard(offer_gate=False)` desactiva las puertas y las ofertas dejan de depender de la señal; no deben mostrarse como resultado válido.
- El fichero de modelo de lenguaje tiene licencia CC BY 2.0 FR con atribución obligatoria a Tatoeba al compartirlo; los pesos y guards son CC0-1.0.
- Riesgo de alucinación: no aplica en el sentido de LLM, pero el readout con modelo de lenguaje puede producir texto plausible no fiel a la señal si se desactivan las puertas.
- Idioma: solo inglés; el vocabulario CTC cubre letras, espacio y `. , ' ?`.
- Los números publicados provienen de un replay offline de un único dataset público, no de un estudio con usuarios.

## Enlaces

- Hugging Face: https://huggingface.co/fidetype/willett-hw-v2
- Repositorio Fidetype: https://github.com/zhangzibo/fidetype
- Licencia y citación de datos de entrenamiento: https://github.com/zhangzibo/fidetype/blob/main/tools/pretrained/hf_cards/willett-hw-v2/README.md#training-data-licence-and-citation
- Dataset de Willett et al. 2021 (Dryad): doi:10.5061/dryad.wh70rxwmv
- Publicación: Willett, F. R., Avansino, D. T., Hochberg, L. R., Henderson, J. M., Shenoy, K. V. High-performance brain-to-text communication via handwriting. Nature 593, 249-254 (2021).
- Tatoeba (atribución del modelo de lenguaje): https://tatoeba.org
