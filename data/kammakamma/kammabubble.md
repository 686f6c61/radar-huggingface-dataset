# kammakamma/KammaBubble

## Resumen

KammaBubble (identificador interno `KAMMA-NEB-01`) es un modelo de clasificación de imágenes desarrollado por el usuario `kammakamma` para detectar burbujas de formación estelar en imágenes infrarrojas del sondeo AllWISE de la NASA. Se trata de una red convolucional pequeña que, a diferencia de los modelos de lenguaje o visión de propósito general, resuelve una tarea muy concreta: decidir si un recorte centrado de 96 × 96 píxeles contiene una burbuja alrededor de una estrella caliente o no.

El modelo se entrenó con 1.500 burbujas y 1.500 campos de comparación del plano de la Vía Láctea, etiquetados por voluntarios del Milky Way Project (Simpson et al. 2012). La inferencia consiste en promediar las predicciones sobre cuatro rotaciones del recorte, lo que reduce la varianza y mejora la robustez frente a orientaciones arbitrarias del campo.

Es relevante porque demuestra un flujo de trabajo reproducible para aplicar aprendizaje profundo ligero a catálogos astronómicos existentes, con pesos safetensors, inferencia en CPU sin dependencias pesadas y una licencia permisiva (CC BY 4.0 para pesos y textos, MIT para el código).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional (CNN) pequeña con promediado sobre cuatro rotaciones |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión por imagen; entrada fija de 96 × 96 píxeles) |
| Tipos de cuantizacion | no disponible (inferencia en PyTorch; el autor indica que corre en CPU sin cuantización específica) |
| Idiomas soportados | en (inglés, según la model card) |
| Licencia | CC BY 4.0 (pesos y textos); MIT (código) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una red convolucional de tamaño reducido, tal como describe el autor: "small convolutional network, averaged over four rotations". No se detallan número de capas, canales, kernel ni funciones de activación en la información disponible. La entrada son recortes de color AllWISE (producto HiPS `CDS/P/allWISE/color`) de 96 × 96 píxeles en formato `uint8` con tres canales `(n, 96, 96, 3)`. En inferencia, la predicción final es el promedio de las salidas sobre cuatro rotaciones del recorte.

El entrenamiento usó 1.500 burbujas y 1.500 campos de comparación situados en el plano de la Vía Llechea, con etiquetas procedentes del Milky Way Project (Simpson et al. 2012) obtenidas vía HEASARC. Los datos de imagen provienen de AllWISE (NASA/JPL-Caltech/UCLA) a través de CDS hips2fits. Las métricas publicadas se obtuvieron mediante validación cruzada por regiones del cielo con todos los pasos de entrenamiento dentro de cada pliegue; el archivo publicado se reentrenó posteriormente con todos los objetos. No se indica si hubo aumento de datos, ajuste fino supervisado adicional ni ciclos de RLHF/DPO (no aplican a un clasificador de imágenes).

## Capacidades

- Clasificación binaria de recortes infrarrojos de 96 × 96 píxeles para detectar burbujas de formación estelar alrededor de estrellas calientes.
- Inferencia determinista con promediado de cuatro rotaciones, que estabiliza la salida frente a la orientación del campo.
- Inferencia en CPU sin dependencias de GPU; el autor menciona que "runs on a CPU, no pickle files" y requiere solo `numpy`, `torch`, `safetensors` y `huggingface_hub`.
- Carga mediante `snapshot_download` y el helper `load("KAMMA-NEB-01", folder=...)` del módulo `kamma_models`, con API `m.predict(pictures)[:, 0]`.
- No dispone de generación de texto, tool calling, soporte de agentes, razonamiento multi-paso ni modo de pensamiento.
- No soporta visión general más allá de la tarea de clasificación para la que fue entrenado.
- Capacidad multilingüe: no aplica; el único idioma declarado es `en`.

## Casos de uso

- **Búsqueda de burbujas en catálogos AllWISE a gran escala**: aplicar el modelo sobre todos los recortes centrados de un catálogo (por ejemplo, fuentes de 2MASS o AllWISE) para priorizar candidatos a burbuja antes de inspección visual o confirmación espectroscópica.
- **Validación de candidatas del Milky Way Project**: usar KammaBubble como filtro automático para volver a puntuar burbujas propuestas por voluntarios o por otros catálogos (p. ej. Churchwell et al. o SIMBAD) y detectar posibles falsos positivos o duplicados.
- **Estudio de regiones de formación estelar masiva**: combinar la salida del clasificador con datos de Gaia DR3 de estrellas OB para medir la fracción de estrellas calientes que presentan burbuja asociada en una región concreta del plano galáctico.
- **Pipeline reproducible de astronomía**: integrar el modelo en un script que descargue recortes mediante `hips2fits` y produzca una tabla de probabilidades por objeto; el flujo completo corre en CPU y no requiere GPU, lo que simplifica la reproducibilidad.
- **Selección de muestras para seguimiento**: priorizar candidatos para observaciones de seguimiento (espectroscopía de perfiles de Hα, líneas de polvo, etc.) ordenando por la probabilidad de burbuja, dada la métrica de 64 % de burbujas detectadas a un 1 % de falsas alarmas.
- **Docencia y experimentación metódica**: servir de caso de estudio para validación cruzada por regiones del cielo y para evaluar técnicas sencillas (promediado sobre rotaciones) en un problema de clasificación real.

## Benchmarks y rendimiento

Los únicos datos publicados en la información proporcionada son las métricas de validación cruzada por región del cielo:

| Metrica | Valor |
|---|---|
| Precisión (cross-validation por region del cielo) | 91,4 % (correctos) |
| AUC | 0,969 |
| Tasa de deteccion de burbujas a 1 % de falsas alarmas | 64 % |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K ni similares) en la información disponible; no aplican a esta tarea.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible en la model card. Dado que el autor indica que el modelo "runs on a CPU", la huella de memoria debería ser muy pequeña; sin embargo, el número de parámetros no se publica en la información disponible.
- **GPU recomendadas**: el autor indica explícitamente ejecución en CPU; no se recomiendan GPU específicas. Cualquier GPU con soporte de PyTorch podría ejecutarlo, pero no se documenta.
- **¿Cabe en consumer GPU?**: sí, por diseño (inferencia en CPU); no se especifican modelos concretos.
- **Opciones de despliegue**: inferencia directa con PyTorch a través del helper `kamma_models.load(...)`; descarga de pesos con `huggingface_hub.snapshot_download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput estimados**: no disponibles. No se публиcan tiempos por imagen ni lotes por segundo.

## Comparativa con modelos similares

No se han encontrado en la información proporcionada modelos comparables de la misma categoría (clasificadores de burbujas de formación estelar sobre recortes AllWISE) con los que hacer una comparativa rigurosa. Las alternativas habituales en astronomía para este tipo de tarea serían clasificadores CNN custom entrenados por el propio grupo, cuyas métricas no están disponibles para comparar.

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KammaBubble (KAMMA-NEB-01) | no disponible | recorte fijo 96 × 96 px | 91,4 % acc., AUC 0,969 (CV por region) | CC BY 4.0 (pesos) / MIT (codigo) | Hugging Face + GitHub |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Etiquetas ruidosas**: las etiquetas provienen de voluntarios del Milky Way Project, lo que introduce variabilidad y posibles errores sistemáticos en el entrenamiento.
- **Supuestos de entrada estrictos**: los recortes deben estar centrados y tener un ancho aproximado de cuatro veces el radio de la burbuja. Desviaciones en el centrado o la escala degradan la precisión de forma no cuantificada en la información disponible.
- **Diferencia entre validación y cielo real**: el propio autor advierte de que "real sky has far fewer bubbles than the test", por lo que la tasa de verdaderos positivos a 1 % de falsas alarmas (64 %) puede no trasladarse directamente a un sondeo a gran escala con prevalencia real muy baja.
- **Sesgo de selección**: el modelo se entrenó solo con campos del plano de la Vía Láctea y con el producto AllWISE; su rendimiento en otras regiones o en otros sondeos infrarrojos no está caracterizado.
- **Alcance limitado**: solo clasifica la tarea concreta; no es un modelo de visión general ni tiene capacidades de generación de texto, agentes o tool calling.
- **Licencia**: pesos y textos bajo CC BY 4.0 (atribución obligatoria), código MIT. El uso comercial está permitido bajo esas condiciones; conviene citar el crédito solicitado por el autor ("Found with the help of KammaBubble v1.0 (KAMMA-NEB-01) by KammaKamma").
- **Origen asistido por IA**: la model card indica "Made with the help of AI (Claude)"; conviene revisar la documentación del repositorio antes de uso en producción.
- **Sin datos de rendimiento de producción**: no hay latencias, throughput ni métricas de calibración probabilística publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/kammakamma/KammaBubble
- Repositorio GitHub de KammaKamma: https://github.com/KammaKamma/kamma-models
- Milky Way Project (Simpson et al. 2012) vía HEASARC: https://heasarc.gsfc.nasa.gov/
- Producto HiPS AllWISE en CDS (origen de los recortes): `CDS/P/allWISE/color` vía CDS hips2fits
- Todo lo demás (paper específico, demo, dataset propio): no disponible en la información proporcionada.
