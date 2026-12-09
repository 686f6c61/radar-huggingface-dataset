# anasrz/keras-bio-proteinmpnn-s-48-020

## Resumen

ProteinMPNN es un modelo de diseño inverso de proteínas (*inverse folding*): dada una estructura tridimensional de proteína, predice la secuencia de aminoácidos que la plegaría de forma estable. Este repositorio concreto, `anasrz/keras-bio-proteinmpnn-s-48-020`, es una conversión del checkpoint original `dauparas/ProteinMPNN:s_48_020` (el modelo entrenado para proteínas solubles con un nivel de ruido de 0,20 Å) a Keras 3 nativo, con soporte multi-backend para TensorFlow, PyTorch y JAX.

La relevancia de esta conversión es de infraestructura: permite ejecutar ProteinMPNN dentro del ecosistema Keras 3 sin depender de PyTorch de forma exclusiva, facilitando su integración en pipelines existentes de TensorFlow o JAX y su exportación a formatos como SavedModel o TFLite. La librería `keras-bio` actúa como capa de abstracción y expone tanto una clase de modelo (`ProteinMPNNModel`) como un mecanismo de descarga vía `keras_bio.hub.pull`.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, un tamaño de 0,0 GB (lo que sugiere que los pesos pueden no estar materializados o que el conteo se redondea) y fue creado el 2026-12-09. No se dispone de información sobre parámetros, contexto ni datos de entrenamiento en la información proporcionada más allá de la referencia al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ProteinMPNN (message passing en grafo de residuos, encoder-decoder con atención sobre vecinos k-NN); conversión a Keras 3 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (opera sobre grafos de residuos, no sobre secuencias de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo biológico, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | no disponible (repo de 0,0 GB; presumiblemente pesos Keras/HDF5 o SavedModel, no confirmado) |

## Arquitectura y entrenamiento

ProteinMPNN es una red de message passing sobre el grafo de residuos de la proteína. El encoder propaga información entre residuos vecinos (típicamente k=48 vecinos, de ahí el sufijo `s_48` en el nombre del checkpoint) y el decoder genera la secuencia de aminoácidos de forma autorregresiva o mediante un esquema de orden aleatorio, condicionada por la estructura de backbone (coordenadas N, Cα, C, O). El sufijo `020` indica el nivel de ruido gaussiano (0,20 Å) aplicado a las coordenadas durante el entrenamiento, lo que hace al modelo más robusto a estructuras experimentales imperfectas.

Esta conversión mantiene la arquitectura del modelo original `dauparas/ProteinMPNN` pero la reimplementa en Keras 3 con operaciones compatibles con los backends TensorFlow, PyTorch y JAX. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset (el original usa PDB con filtros de calidad) ni sobre si se aplicó RLHF/DPO (no aplicable en este dominio). La innovación destacable es la portabilidad multi-backend y la integración con el hub de `keras-bio`.

## Capacidades

- Diseño inverso de proteínas: dada una estructura 3D, genera secuencias de aminoácidos compatibles con ese backbone.
- Modelado de proteínas solubles: el checkpoint `s_48_020` está entrenado específicamente para proteínas solubles, no para membranales.
- Robustez a ruido estructural: tolera coordenadas con ruido de hasta ~0,20 Å, útil con estructuras predichas (AlphaFold, ESMFold) o cristalográficas de resolución media.
- Ejecución multi-backend: TensorFlow, PyTorch y JAX mediante Keras 3.
- Integración con Keras: carga vía `ProteinMPNNModel.from_pretrained` o `keras_bio.hub.pull`.
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Rediseño de secuencias para cristalografía: dada una estructura resuelta por rayos X, generar secuencias que mantengan el plegamiento pero mejoren la solubilidad o la expresabilidad en huéspedes recombinantes.
- Ingeniería de proteínas de novo: combinar con generadores de backbone (RFdiffusion, Chroma) para producir secuencias que se plieguen en las estructuras diseñadas.
- Optimización de estabilidad térmica: muestrear múltiples secuencias por estructura y filtrar por predictores de estabilidad (FoldX, Rosetta) para seleccionar candidatos.
- Pipeline de diseño en Keras/TensorFlow: integrar el modelo en flujos existentes de TF sin introducir dependencia de PyTorch, aprovechando la conversión multi-backend.
- Docencia y prototipado: cargar el modelo con dos líneas de código (`keras_bio.hub.pull`) para experimentar con inverse folding en entornos Jupyter.
- Generación de librerías de variantes: producir decenas de secuencias por sitio para cribados experimentales de alta throughput, aprovechando la naturaleza generativa del decoder.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye métricas de recovery, perplexity ni comparaciones con el modelo original.

## Requisitos de hardware

- VRAM estimada: no disponible (no se especifican parámetros; el ProteinMPNN original ronda los 1,7 M de parámetros y cabe holgadamente en cualquier GPU consumer).
- GPU recomendadas: no disponible; por el tamaño típico de ProteinMPNN, cualquier GPU con ≥4 GB debería ser suficiente.
- GPU consumer: presumiblemente sí (GTX 1060, RTX 2060, RTX 3060 o superiores), aunque no confirmado en la información.
- Opciones de despliegue: Keras 3 con backend TensorFlow, PyTorch o JAX; exportación potencial a SavedModel/TFLite no confirmada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| anasrz/keras-bio-proteinmpnn-s-48-020 | no disponible | no aplica | MIT | Hugging Face (keras-bio) |
| dauparas/ProteinMPNN (original) | ~1,7 M (referencia) | no aplica | MIT | GitHub (PyTorch) |
| ESM-IF1 (Meta) | ~142 M (referencia) | no aplica | MIT | GitHub / HF |
| LigandMPNN | no disponible | no aplica | MIT | GitHub |

Los datos de parámetros de los modelos comparables son referencias externas al repositorio y no se confirman en la información proporcionada; se incluyen solo como orientación de categoría.

## Limitaciones y advertencias

- Entrenado para proteínas solubles: el checkpoint `s_48_020` no está optimizado para proteínas de membrana ni para complejos con ligandos.
- Sin métricas publicadas: no hay benchmarks en el repo que permitan validar la fidelidad de la conversión frente al modelo original de PyTorch.
- Repositorio vacío o casi vacío (0,0 GB): existe riesgo de que los pesos no estén efectivamente disponibles o de que la descarga falle; conviene verificar antes de integrar en producción.
- Sin descargas ni validación comunitaria: 0 descargas y 0 likes implican ausencia de evidencia empírica de uso.
- Licencia MIT: permite uso comercial, pero conviene revisar la licencia del modelo original (`dauparas/ProteinMPNN`, también MIT) por si hubiera condiciones adicionales.
- No es un modelo de lenguaje: no admite prompts en lenguaje natural ni tool calling; la interfaz es programática sobre estructuras.
- Riesgo de secuencias no funcionales: como todo inverse folding, las secuencias generadas pueden plegarse pero no ser funcionales; requiere filtrado experimental o por predictores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anasrz/keras-bio-proteinmpnn-s-48-020
- Modelo original ProteinMPNN: https://github.com/dauparas/ProteinMPNN
- Checkpoint original `s_48_020`: referenciado en la model card como `dauparas/ProteinMPNN:s_48_020`
- Librería `keras-bio`: referenciada en la model card (sin URL explícita)
- Paper de ProteinMPNN (Dauparas et al., Science 2022): no incluido en la información proporcionada
