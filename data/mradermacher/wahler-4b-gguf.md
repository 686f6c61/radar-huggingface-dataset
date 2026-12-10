# mradermacher/Wahler-4B-GGUF

## Resumen

Wahler-4B es un modelo de decisión (decision model) de 4.205.751.296 parámetros, desarrollado originalmente por eschatialabs y cuantizado a GGUF por mradermacher. Su propósito no es la generación de texto libre, sino la clasificación de texto y la toma de decisiones calibrada: está diseñado para tareas de enrutamiento, triaje y razonamiento con estimación explícita de incertidumbre mediante técnicas de calibración y predicción conforme (conformal prediction). Esto lo sitúa en la categoría de modelos pequeños orientados a despliegue local y en dispositivo (on-device).

El modelo se construye sobre una base etiquetada como qwen3.5 en la model card, con soporte declarado para alemán e inglés y un pipeline de text-classification. Su relevancia actual radica en la creciente demanda de componentes ligeros que decidan rutas, clasifiquen consultas o activen modelos mayores con un coste computacional mínimo y con garantías estadísticas sobre la confianza de la decisión.

Esta ficha cubre específicamente la versión GGUF publicada por mradermacher, que ofrece múltiples niveles de cuantización desde Q2_K hasta f16, además de suplementos multimodales (mmproj) que sugieren capacidades de visión en el modelo base. La licencia es Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base declarada como qwen3.5; detalles no disponibles) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | Aleman (de), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La model card identifica el modelo base como eschatialabs/Wahler-4B y lo etiqueta con qwen3.5, lo que sugiere una arquitectura transformer derivada de la familia Qwen. No se dispone de información detallada sobre el número de capas, dimensiones ocultas, mecanismos de atención ni configuración exacta del transformer en la información proporcionada.

En cuanto al entrenamiento, se cita el dataset mertkayacs/jevalt-data y se etiqueta el modelo con conceptos como calibración, predicción conforme, incertidumbre, razonamiento, enrutamiento y triaje. No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste supervisado. Tampoco se detallan innovaciones técnicas como decodificación especulativa o atención lineal. La presencia de ficheros mmproj en la cuantización indica que el modelo base incorpora un proyector multimodal, aunque no se detalla su funcionamiento.

## Capacidades

- Clasificación de texto y toma de decisiones: orientado a tareas de triaje y enrutamiento con salida estructurada.
- Estimación de incertidumbre: incorpora calibración y predicción conforme para cuantificar la confianza de sus decisiones.
- Razonamiento: etiquetado explícitamente como capacidad del modelo.
- Capacidades multimodales: la existencia de ficheros mmproj sugiere procesamiento de imágenes en el modelo base, aunque no se detalla.
- Multilingüe limitado: alemán e inglés declarados.
- Despliegue local y en dispositivo: diseñado como modelo pequeño para ejecución local.
- Compatibilidad con endpoints: etiqueta endpoints_compatible en Hugging Face.
- No se documenta soporte explícito de tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Triaje de consultas en atención al cliente: el modelo clasifica y enruta tickets entrantes hacia el departamento o modelo adecuado, aprovechando su calibración para derivar casos ambiguos a revisión humana cuando la confianza es baja.
- Enrutamiento en pipelines de IA (LLM routing): actúa como primer eslabón que decide si una petición requiere un modelo grande o puede resolverse con uno pequeño, reduciendo coste y latencia.
- Moderación y clasificación de contenido en alemán: su especialización en alemán lo hace adecuado para filtrar o etiquetar contenido en ese idioma con garantías de incertidumbre.
- Sistemas de decisión con conformal prediction: en dominios donde se requiere cobertura estadística garantizada (por ejemplo, clasificación de documentos legales o médicos), el modelo puede integrarse en un marco conforme que controle la tasa de error.
- Despliegue en dispositivo (on-device): con cuantizaciones de 2 a 3 GB, puede ejecutarse en portátiles y estaciones de trabajo sin GPU dedicada para clasificación local de texto sensible.
- Preprocesado en pipelines RAG: clasificar y etiquetar fragmentos documentales antes de la recuperación, o decidir qué documentos requieren indexación.
- Evaluación de riesgo en formularios: clasificación de solicitudes o reclamaciones con umbral de confianza para escalado automático.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,0 GB (Q2_K), 2,8 GB (Q4_K_M), 3,6 GB (Q6_K), 4,6 GB (Q8_0) y 8,5 GB (f16), según los tamaños de fichero publicados.
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM es suficiente para cuantizaciones Q4-Q8; para f16 se recomienda 12 GB o más. En entornos de servidor, una A100 o H100 no aporta ventaja significativa por el reducido tamaño del modelo.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (8/16 GB), RTX 4070 y superiores; también en iGPU y CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. El modelo base en safetensors puede servirse con vLLM o TGI, aunque no se confirma compatibilidad explícita.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Wahler-4B (esta ficha) | 4,2 B | no disponible | Apache 2.0 | Especializado en decisión, calibración y triaje; alemán/inglés |
| Qwen2.5-3B / Qwen3-4B | 3-4 B | 32K-128K (según variante) | Apache 2.0 | Generales, multilingües, sin calibración específica |
| Phi-3.5-mini | 3,8 B | 128K | MIT | Generalista, buen rendimiento en razonamiento y código |
| Llama-3.2-3B | 3,2 B | 128K | Llama 3.2 Community | Generalista, multilingüe |

La comparación con modelos generalistas es aproximada: Wahler-4B no compite en generación abierta sino en clasificación calibrada, un nicho donde los generalistas carecen de garantías de incertidumbre nativas.

## Limitaciones y advertencias

- Información técnica muy escasa: no se detallan contexto, arquitectura exacta ni datos de entrenamiento, lo que dificulta evaluar su idoneidad en producción.
- Idiomas limitados: solo alemán e inglés declarados; su uso en castellano no está soportado oficialmente.
- Riesgo de alucinación: inherente a los modelos transformer; en tareas de clasificación puede producir etiquetas incorrectas, mitigable con los mecanismos de calibración pero no eliminable.
- Sesgos: no documentados; al entrenarse sobre un dataset específico (jevalt-data) puede heredar sesgos de su composición, desconocida.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base eschatialabs/Wahler-4B y del dataset.
- Cuantizaciones bajas (Q2_K, Q3_K_S): pueden degradar la calidad de las decisiones calibradas; se recomienda Q4_K_M o superior para preservar la calibración.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.
- Fecha de creación futura (2026): verificar la vigencia y el mantenimiento del repositorio antes de adoptarlo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Wahler-4B-GGUF
- Modelo base: https://huggingface.co/eschatialabs/Wahler-4B
- Página de descargas del cuantizador: https://hf.tst.eu/model#Wahler-4B-GGUF
- Dataset citado: https://huggingface.co/datasets/mertkayacs/jevalt-data
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
