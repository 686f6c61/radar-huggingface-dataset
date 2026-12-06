# euler314/trackformer-1.1

## Resumen

Trackformer 1.1 es un modelo de investigación para la predicción causal de trayectoria e intensidad de ciclones tropicales, desarrollado por el autor independiente euler314. A diferencia de los grandes modelos de lenguaje, es un modelo de series temporales especializado en meteorología: dado un paquete de entrada con información disponible en el momento de emisión del pronóstico, predice posición, viento máximo sostenido, presión central, radio de viento máximo y los radios de viento R34/R50/R64 en 20 pasos de seis horas hasta +120 h.

El modelo se distribuye como pesos PyTorch bajo licencia MIT y está etiquetado únicamente para inglés. Su relevancia radica en el diseño de "frontera de entrada causal": solo puede usar observaciones y análisis disponibles en el momento de emisión (histórico IBTrACS, campos de análisis atmosférico, contexto de cuenca y geografía estática), sin recurrir a pronósticos de agencias como JMA, JTWC, ECMWF o GFS. Esto lo convierte en una herramienta de investigación reproducible para evaluar predicción de ciclones sin fuga de información futura.

Se trata de una versión anterior conservada sin cambios; el autor mantiene una release más reciente (Trackformer 1.3) y una colección con todas las versiones. El repositorio de Hugging Face ocupa aproximadamente 0,1 GB e incluye módulos Python, calibración, estadísticas de normalización y checkpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de series temporales en PyTorch; no se detalla en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (horizonte de predicción de 20 pasos de 6 h, hasta +120 h) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | checkpoints PyTorch (repo de 0,1 GB); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo (tipo de red, número de capas, mecanismo de atención ni tamaño). Se describe como un modelo causal de trayectoria e intensidad de ciclones tropicales implementado en PyTorch, con cabeceras específicas para estructura de viento (radios R34/R50/R64) que preservan la ordenación esperada R34 >= R50 >= R64 cuando la cabecera de estructura está habilitada. El repositorio incluye módulos Python, calibración, estadísticas de normalización y checkpoints con semillas.

El entrenamiento se apoya en el histórico de trayectoria e intensidad de IBTrACS y en campos de análisis atmosférico disponibles en el momento de emisión, junto con resúmenes causales de tormentas cercanas, contexto de cuenca y características estáticas de geografía y tierra/mar. El modelo no utiliza pronósticos de agencias ni campos meteorológicos de plazos positivos como entrada; las observaciones posteriores y las etiquetas de best-track se emplean únicamente para verificación tras congelar el pronóstico. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Predicción de trayectoria: latitud y longitud para 20 plazos de seis horas (hasta +120 h), con salida de forma 20 x 2 en grados.
- Predicción de intensidad: viento máximo sostenido en nudos (estimación de 1 minuto) y presión central en hPa.
- Predicción de estructura: radio de viento máximo en kilómetros y radios R34, R50 y R64 en cuatro cuadrantes, en kilómetros.
- Restricciones físicas en salidas de radio: valores no negativos y orden R34 >= R50 >= R64 cuando la cabecera de estructura está activa.
- Entrada causal estricta: solo observaciones y análisis disponibles en el momento de emisión.
- Soporte de máscaras de validez para valores de radio o análisis ausentes.
- Capacidades multilingües: no disponibles; etiquetado únicamente para inglés.
- Tool calling, agentes, visión, audio o modo de razonamiento: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en predicción de ciclones tropicales: el modelo permite estudiar la habilidad de pronóstico a 120 h sin fuga de información futura, comparando predicciones cong el best-track de IBTrACS posterior a la emisión.
- Evaluación comparativa de métodos causales: sirve como referencia para medir cuánto se degrada la predicción cuando se prohíbe el uso de pronósticos oficiales como entrada.
- Análisis de estructura de viento: la predicción de R34/R50/R64 en cuatro cuadrantes permite estudiar la evolución de la extensión del campo de vientos, relevante para investigación de impacto costero.
- Docencia y formación en meteorología tropical: el paquete de entrada causal y el wrapper de predicción incluido facilitan reproducir experimentos con datos históricos de IBTrACS.
- Desarrollo de pipelines de verificación: el flujo descrito (congelar pronóstico, comparar después con observaciones) sirve para construir sistemas de evaluación reproducibles.
- Prototipado de interfaces de visualización: la demo interactiva en vivo puede adaptarse como base para explorar trayectorias e intensidades predichas en entornos de investigación.
- Estudio de calibración y normalización: el repositorio incluye estadísticas y calibración que permiten analizar la incertidumbre de las salidas en distintos regímenes de cuenca.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio completo ocupa aproximadamente 0,1 GB, lo que sugiere un modelo pequeño que probablemente cabe en GPU de consumo, pero no se confirma en la información disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; por el tamaño del repositorio es plausible, pero no se dispone de datos.
- Opciones de despliegue: el modelo se ejecuta mediante el wrapper de predicción incluido en el repositorio (PyTorch); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de predicción causal de ciclones tropicales ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- No es un sistema operativo de alerta: el autor prohíbe explícitamente su uso para evacuación, aviación, gestión marítima, emergencias u otras decisiones críticas para la seguridad.
- Es una versión anterior (1.1) conservada sin cambios; el autor recomienda la release más reciente (1.3) para nuevos usos.
- Solo admite inglés como idioma etiquetado; no se documentan capacidades multilingües.
- La arquitectura, el tamaño y los datos de entrenamiento no están documentados en la model card, lo que dificulta la reproducibilidad completa.
- Riesgo de alucinación no aplicable en el sentido de los LLM, pero sí existe riesgo de predicciones físicamente implausibles fuera de las condiciones de entrenamiento.
- El uso de entradas causales es obligatorio: sustituir una entrada ausente por una observación futura o un pronóstico oficial invalida la evaluación.
- Las salidas de radio requieren preservar la máscara de validez para valores ausentes; ignorarla puede producir resultados incorrectos.
- Licencia MIT: permite uso comercial, pero el propio autor restringe el uso operativo y de seguridad crítica en la model card.
- La demo en vivo es una interfaz de visualización e investigación, no un servicio de alerta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/euler314/trackformer-1.1
- Modelo relacionado (typhoon-predict): https://huggingface.co/euler314/typhoon-predict
- Release más reciente (Trackformer 1.3): https://huggingface.co/euler314/trackformer-1.3
- Colección TrackFormer: https://huggingface.co/collections/euler314/trackformer-6b15798cd5d5a1aeb69dc8c9
- Release en GitHub: https://github.com/yu314-coder/typhoon-predict/releases/tag/trackformer-1.1
- Demo interactiva: https://yu314-coder.github.io/typhoon-tracks.html
