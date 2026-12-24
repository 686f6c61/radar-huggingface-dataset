# cyttic/exp42-ctc-b1-pinkasreal-k3p-seed43

## Resumen

`exp42-ctc-b1-pinkasreal-k3p-seed43` es un modelo de reconocimiento de texto manuscrito histórico (lectura CTC, *Connectionist Temporal Classification*) desarrollado por el usuario `cyttic`. Se trata de un ajuste fino desde cero (*finetune from scratch*) con semilla 43 sobre 83 líneas reales del corpus Pinkas, un conjunto de documentos manuscritos hebreos históricos publicado por Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, licencia CC-BY-4.0). El modelo pertenece a la familia de experimentos `exp42`, en la variante `b1_k3`, y su cometido es transcribir líneas manuscritas de libros de registro comunitarios (*pinkasim*).

El modelo tiene 87.279.756 parámetros almacenados en un único archivo `safetensors` de aproximadamente 0,3 GB, lo que sitúa su tamaño en la franja de los modelos de visión y OCR de tamaño medio. El repositorio incluye además `results.json`, `dev_predictions.tsv` y el registro de entrenamiento. Su relevancia radica en que aborda una tarea de nicho —OCR de manuscritos históricos en hebreo— con muy pocos datos de entrenamiento (83 líneas reales), lo que lo convierte en un caso de estudio útil para evaluar estrategias de ajuste con recursos limitados.

Los resultados publicados en la model card son modestos: CER de 0,7439 y WER de 1,0597 sobre 3 páginas de desarrollo (108 líneas, con estirado de contraste y decodificación voraz). Esto indica que el modelo está en una fase experimental temprana y no está listo para producción sin un ajuste adicional sustancial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal CTC para lectura de líneas manuscritas (arquitectura interna no detallada) |
| Parámetros totales | 87.279.756 |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (solo se publican pesos en precisión completa) |
| Idiomas soportados | No disponible en metadatos; el corpus Pinkas es de manuscritos hebreos históricos |
| Licencia | CC-BY-NC-SA 4.0 |
| Formato de pesos | `safetensors` |

## Arquitectura y entrenamiento

El modelo es una red de reconocimiento de texto entrenada con pérdida CTC, diseñada para mapear imágenes de líneas manuscritas a secuencias de caracteres sin necesidad de alineamiento previo. La model card no detalla el *backbone* concreto (no se especifica si es CNN, transformer o híbrido), por lo que no es posible confirmar la arquitectura interna más allá de la cabeza CTC. El ajuste se realizó desde cero (*finetune from scratch*) con semilla 43, sobre 83 líneas reales extraídas de 3 páginas del corpus Pinkas.

Los datos de entrenamiento provienen del *Pinkas Dataset* (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0), que recopila manuscritos de registros comunitarios hebreos. No se informa del número de tokens ni de la composición exacta del conjunto, ni de si hubo etapas de refuerzo o preferencia (RLHF/DPO), algo esperable en un modelo de OCR. La evaluación en desarrollo se realizó sobre 3 páginas y 108 líneas con estirado de contraste y decodificación voraz, lo que sugiere un preprocesado específico de las imágenes de entrada.

## Capacidades

- Reconocimiento de texto manuscrito (*handwritten text recognition*) a nivel de línea mediante decodificación CTC.
- Transcripción de manuscritos históricos hebreos del corpus Pinkas.
- Decodificación voraz (*greedy decoding*) validada en el conjunto de desarrollo.
- No se documentan capacidades de generación de texto libre, razonamiento, código, matemáticas, visión general ni audio.
- No se documenta soporte de *tool calling*, *function calling* ni comportamiento agéntico.
- No se documenta capacidad multilingüe más allá del corpus de entrenamiento.
- No se documenta modo de razonamiento (*thinking*) ni etiquetas think.

## Casos de uso

- Digitalización de archivos comunitarios históricos: el modelo puede transcribir líneas de libros de registro (*pinkasim*) para proyectos de preservación documental, aprovechando su entrenamiento específico en ese tipo de manuscrito.
- Investigación en HTR (reconocimiento de texto manuscrito): sirve como línea base experimental para comparar estrategias de ajuste con pocos datos (83 líneas) frente a modelos preentrenados de mayor tamaño.
- Etiquetado asistido en proyectos de humanidades digitales: las predicciones pueden usarse como borrador inicial que un paleógrafo corrige, reduciendo el coste de transcripción manual.
- Generación de datos sintéticos o aumentados: al ser un modelo pequeño (0,3 GB), puede ejecutarse en local para preanotar grandes lotes de imágenes antes de un entrenamiento posterior más robusto.
- Evaluación de preprocesado de imagen: el flujo validado (estirado de contraste y decodificación voraz) puede reproducirse para medir el impacto del preprocesado en la tasa de error de carácter.
- Reproducibilidad científica: el repositorio incluye `results.json`, `dev_predictions.tsv` y el registro de entrenamiento, lo que permite replicar el experimento y auditar las métricas publicadas.
- Prototipado de pipelines de OCR en dispositivos con recursos limitados: su tamaño reducido permite integrarlo en entornos sin GPU de gama alta, siempre que se acepte la precisión actual como experimental.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible son los de desarrollo del propio autor:

| Conjunto | Métrica | Valor |
|---|---|---|
| Dev (3 páginas, 108 líneas, contraste estirado, greedy) | CER | 0,7439 |
| Dev (3 páginas, 108 líneas, contraste estirado, greedy) | WER | 1,0597 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 0,35 GB solo para pesos, más el *overhead* de activaciones; en la práctica, menos de 1 GB para procesar imágenes de línea.
- VRAM estimada en fp16/bf16: aproximadamente 0,18 GB para pesos, más activaciones; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; no se requiere A100, H100 ni RTX 4090. Una GTX 1650, RTX 3050 o incluso CPU moderna pueden ejecutar la inferencia.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU consumer actuales y en muchas integradas.
- Opciones de despliegue: al publicarse solo en `safetensors` sin scripts de inferencia documentados, el despliegue requiere cargar los pesos con PyTorch o similar; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; al ser un modelo de 87 M de parámetros, la latencia por línea debería ser de milisegundos en GPU y de decenas o cientos de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `exp42-ctc-b1-pinkasreal-k3p-seed43` | 87,3 M | No disponible | CER 0,7439 / WER 1,0597 en dev propio | CC-BY-NC-SA 4.0 | Hugging Face (`cyttic`) |
| Modelos HTR preentrenados tipo Kraken | No disponible en esta ficha | No disponible | No disponible | Varía (a menudo MIT/GPL) | Repositorios públicos |
| Modelos OCR generalistas (p. ej. TrOCR) | No disponible en esta ficha | No disponible | No disponible | Varía | Hugging Face |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa fiable con alternativas concretas; las filas de modelos comparables se incluyen solo como referencia de categoría y sus valores deben consultarse en sus respectivas fichas.

## Limitaciones y advertencias

- Precisión muy limitada: CER de 0,7439 y WER de 1,0597 implican que la mayoría de caracteres y palabras se transcriben incorrectamente; no es apto para producción sin un ajuste adicional.
- Entrenado con solo 83 líneas reales de 3 páginas, lo que provoca un riesgo alto de sobreajuste y de baja generalización a otras manos, épocas o calidades de escaneo.
- Sesgos conocidos: no documentados, pero el corpus Pinkas está restringido a un tipo concreto de manuscrito hebreo histórico, por lo que el modelo no cubrirá otras escrituras ni idiomas.
- Riesgo de alucinación en la decodificación CTC: puede generar secuencias plausibles pero incorrectas en imágenes ambiguas o con ruido.
- Restricción de licencia: CC-BY-NC-SA 4.0 prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas, además de atribución.
- El corpus de entrenamiento (Pinkas, CC-BY-4.0) impone obligaciones de atribución a Rabaev, Kurar Barakat y El-Sana.
- No se documentan idiomas soportados en los metadatos del Hub, lo que dificulta la verificación de cobertura lingüística.
- No se publican scripts de inferencia ni preprocesado reproducible más allá de la descripción textual (estirado de contraste, decodificación voraz).
- Licencia no comercial y métricas experimentales hacen que el modelo deba tratarse como material de investigación, no como componente de un sistema desplegado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b1-pinkasreal-k3p-seed43
- Corpus Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): referencia citada en la model card; no se incluye URL directa en la información disponible.
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
