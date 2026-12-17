# alejandrog-alt/promoter-models

## Resumen

`alejandrog-alt/promoter-models` es un repositorio de modelos de clasificación binaria de secuencias de ADN para la detección de promotores humanos, desarrollado como proyecto de clase (GWU, DATS 6312, Grupo 4: Alejandro Gomez, Dan Kerchner e Ilgaz Kuscu). Cada modelo recibe una secuencia de 300 letras (A, C, G, T) y predice si corresponde a un promotor. El repositorio agrupa varios enfoques por miembro del equipo: regresión logística, BiLSTM y DNABERT-2 en dos variantes (congelado y ajustado finamente).

El modelo base es `zhihan1996/DNABERT-2-117M`, un transformer de 117 millones de parámetros preentrenado sobre genomas para representaciones de ADN. Los datos proceden de `prom_300_all` del benchmark GUE del artículo de DNABERT-2, limpiados por el equipo. El repositorio ocupa 3,7 GB por incluir los pesos de las variantes DNABERT-2 junto a los modelos ligeros basados en joblib.

Su relevancia es acotada: se trata de un artefacto académico con 0 descargas y 0 likes, sin licencia declarada y sin especificaciones detalladas en la model card, por lo que debe tratarse como material de referencia o reproducción de experimentos, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Varias: regresión logística y BiLSTM (modelos ligeros en joblib) y DNABERT-2 (transformer) congelado y ajustado finamente |
| Parametros totales | 117M en el modelo base DNABERT-2; no disponible para las variantes ligeras |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Secuencias de 300 nucleótidos (entrada fija de 300 tokens) |
| Tipos de cuantizacion | No disponible (pesos en joblib y safetensors/PyTorch según variante) |
| Idiomas soportados | No aplica (secuencias de ADN: A, C, G, T) |
| Licencia | No disponible |
| Formato de pesos | joblib (regresión logística y BiLSTM) y pesos del modelo base DNABERT-2 para las variantes transformer |

## Arquitectura y entrenamiento

El repositorio combina tres familias de modelos. La regresión logística y la BiLSTM son líneas base entrenadas sobre características de las secuencias de 300 nucleótidos; la BiLSTM procesa la secuencia como texto y captura dependencias locales. Las variantes DNABERT-2 emplean el transformer de 117M parámetros `zhihan1996/DNABERT-2-117M`, bien con el encoder congelado y una cabeza de clasificación entrenada encima, bien con ajuste fino completo sobre la tarea de detección de promotores.

El conjunto de datos es `prom_300_all` del benchmark GUE asociado al artículo de DNABERT-2, limpiado por el equipo. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO (no aplicables en este contexto de clasificación). Tampoco se describe ninguna innovación técnica más allá del uso de DNABERT-2 como encoder.

## Capacidades

- Clasificación binaria de secuencias de ADN de 300 nucleótidos: promotor o no promotor.
- Procesamiento de entradas de longitud fija (300 caracteres del alfabeto A, C, G, T).
- Variantes ligeras (regresión logística, BiLSTM) aptas para inferencia en CPU.
- Variantes DNABERT-2 con mayor capacidad representacional, en modo congelado o ajustado finamente.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de visión, audio o modo de razonamiento.
- Aplicación web de demostración en Streamlit que carga los modelos pequeños desde GitHub y los DNABERT-2 desde este repositorio.

## Casos de uso

- Anotación preliminar de genomas: clasificar ventanas de 300 pb para localizar regiones candidatas a promotor antes de validación experimental, usando la variante DNABERT-2 ajustada finamente como filtro de alta sensibilidad.
- Docencia y reproducción de experimentos: comparar líneas base (regresión logística, BiLSTM) frente a un transformer preentrenado en ADN, con código y pesos disponibles en el repositorio.
- Prototipado rápido en CPU: desplegar la regresión logística o la BiLSTM en un servidor sin GPU para cribar secuencias a bajo coste.
- Integración en pipelines bioinformáticos: usar la salida binaria como paso de filtrado previo a herramientas de predicción de sitios de inicio de transcripción.
- Análisis de variantes: evaluar si mutaciones puntuales en una ventana de 300 pb alteran la predicción de promotor, comparando la salida del modelo antes y después de la mutación.
- Demostración interactiva: la app de Streamlit permite a usuarios no técnicos introducir secuencias y obtener la predicción, útil en contextos educativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Modelos ligeros (regresión logística, BiLSTM): inferencia en CPU, sin VRAM dedicada; el repositorio los carga desde GitHub en la app de demostración.
- DNABERT-2 (117M parámetros): aproximadamente 0,5-1 GB de VRAM en precisión FP32/FP16 para inferencia por lotes pequeños; el tamaño del repositorio (3,7 GB) incluye los pesos de todas las variantes.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más (RTX 3060, RTX 4090) es suficiente para las variantes DNABERT-2; A100/H100 no son necesarias.
- Cabe en GPU consumer: sí, incluidas GPU de gama de entrada.
- Opciones de despliegue: carga directa con PyTorch/Transformers para DNABERT-2 y joblib para los modelos ligeros; la app de Streamlit sirve como referencia de despliegue. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alejandrog-alt/promoter-models | 117M (DNABERT-2) y ligeros | 300 nucleótidos | Detección de promotores | No disponible | Hugging Face (0 descargas) |
| zhihan1996/DNABERT-2-117M | 117M | No disponible | Representaciones de ADN (modelo base) | No disponible en la información | Hugging Face |
| Modelos del benchmark GUE | No disponible | No disponible | Varias tareas de genómica | No disponible | Benchmark publicado con DNABERT-2 |

La comparativa se limita al modelo base y al benchmark de origen, ya que no se dispone de datos de rendimiento ni de especificaciones de alternativas concretas en la información proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no hay autorización explícita para uso comercial; debe contactarse con el autor antes de cualquier uso fuera de ámbito académico.
- Proyecto de clase sin mantenimiento documentado: 0 descargas y 0 likes, creado y actualizado en diciembre de 2026 según los metadatos.
- Entrada restringida a secuencias de exactamente 300 nucleótidos; no se documenta comportamiento con longitudes distintas.
- Sin métricas publicadas: no hay evidencia de precisión, recall ni comparación cuantitativa con el estado del arte.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y negativos en la clasificación, sin tasas de error documentadas.
- La carpeta `ilgaz/` está reservada y puede no contener modelos.
- Los modelos DNABERT-2 requieren descargar pesos de varios cientos de MB desde el repositorio, lo que condiciona el despliegue en entornos con ancho de banda limitado.
- No se documenta sesgo ni composición del dataset más allá de la referencia a `prom_300_all` limpio del equipo.

## Enlaces

- Hugging Face: https://huggingface.co/alejandrog-alt/promoter-models
- Modelo base: https://huggingface.co/zhihan1996/DNABERT-2-117M
- Demo online: https://promoter-detector-group4.streamlit.app
- Código: https://github.com/kerchner/Final-Project-Group4
