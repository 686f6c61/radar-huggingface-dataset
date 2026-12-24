# MannLabs/alphanovo

## Resumen

AlphaNovo es un modelo de aprendizaje profundo desarrollado por MannLabs para secuenciación de novo de péptidos a partir de espectros de masas en tándem (MS/MS). El modelo lee un espectro de masas y escribe la secuencia del péptido sin necesidad de una base de datos proteica de referencia, lo que permite identificar péptidos que los motores de búsqueda tradicionales no pueden explicar.

La arquitectura se compone de un codificador de espectros compartido que alimenta dos decodificadores: uno que genera la secuencia desde el extremo N-terminal y otro desde el extremo C-terminal. Adicionalmente, una cabeza de confianza asigna a cada candidato una probabilidad de ser correcto. Los pesos se distribuyen en un único checkpoint de 1,09 GB en formato PyTorch (`alphanovo.ckpt`).

El modelo es relevante en proteómica computacional porque aborda el problema del "proteoma oculto": péptidos presentes en las muestras que no aparecen en las bases de datos de referencia. AlphaNovo propone candidatos que después pueden añadirse a la base de datos y confirmarse con motores de búsqueda establecidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de espectros compartido con dos decodificadores (N-terminal y C-terminal) y cabeza de confianza |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de proteómica, no de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch checkpoint (`alphanovo.ckpt`, 1,09 GB) |

## Arquitectura y entrenamiento

AlphaNovo emplea un esquema de codificador-decodificador dual. Un codificador compartido procesa el espectro de masas en tándem y genera una representación que alimenta simultáneamente dos decodificadores: uno que escribe la secuencia peptídica desde el extremo N-terminal y otro desde el extremo C-terminal. Esta doble dirección permite contrastar y validar las predicciones. Una cabeza de confianza adicional asigna a cada candidato una probabilidad de corrección, lo que facilita el filtrado en producción.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El modelo se distribuye como checkpoint PyTorch y la librería asociada (`alphanovo`) gestiona la inferencia sobre ficheros Thermo raw, mzML, MGF o HDF.

## Capacidades

- Secuenciación de novo de péptidos a partir de espectros de masas en tándem (MS/MS) sin base de datos proteica.
- Generación bidireccional de secuencias: desde el extremo N-terminal y desde el extremo C-terminal.
- Asignación de una probabilidad de confianza a cada candidato peptídico.
- Procesamiento de ficheros Thermo raw, mzML, MGF y HDF, así como directorios completos de los mismos.
- Modo de coincidencia de precursor por ppm para ficheros MGF.
- Integración con motores de búsqueda establecidos para confirmar los candidatos añadidos a la base de datos.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Descubrimiento del proteoma oculto: AlphaNovo genera secuencias candidatas para espectros que la base de datos de referencia no explica; esos candidatos se añaden a la base de datos y se confirman con motores de búsqueda establecidos, ampliando la cobertura del proteoma identificado.
- Análisis de muestras con proteínas no anotadas: en estudios de organismos poco caracterizados o de variantes no incluidas en las bases de datos, el modelo propone secuencias sin depender de una referencia previa.
- Validación cruzada de identificaciones: los dos decodificadores (N-terminal y C-terminal) permiten contrastar la coherencia de las secuencias generadas, y la cabeza de confianza permite priorizar los candidatos más fiables.
- Flujos de proteómica de alto rendimiento: la inferencia acepta directorios completos de ficheros raw, mzML, MGF o HDF, lo que facilita el procesamiento por lotes en pipelines de laboratorio.
- Detección de péptidos modificados o variantes: al no depender de una base de datos, el modelo puede proponer secuencias que difieren de las anotadas y que después se confirman con búsquedas dirigidas.
- Investigación en biología de sistemas y descubrimiento de biomarcadores: la identificación de péptidos no anotados puede revelar candidatos relevantes en estudios comparativos de muestras clínicas o experimentales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El checkpoint ocupa 1,09 GB en disco, lo que sugiere un modelo de tamaño moderado que cabe en GPU de consumo.
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del checkpoint (1,09 GB) es razonable esperar que quepa en GPU de consumo con 8-16 GB de VRAM, aunque el dato no está confirmado.
- GPU recomendadas: no disponible.
- Opciones de despliegue: la librería oficial `alphanovo` mediante el comando `alphanovo-inference`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AlphaNovo | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (MannLabs/alphanovo) |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no soporta generación de texto, código, razonamiento general ni capacidades multilingües.
- La precisión de las secuencias generadas depende de la calidad del espectro de entrada; no se han publicado métricas de rendimiento en la información disponible.
- La cabeza de confianza asigna probabilidades, pero no se documentan umbrales recomendados ni calibración.
- Los candidatos generados deben confirmarse con motores de búsqueda establecidos antes de considerarse identificaciones definitivas.
- Licencia Apache 2.0: permite uso comercial con las condiciones estándar de la licencia (atribución y aviso de cambios).
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, lo que indica que es un modelo reciente y poco adoptado todavía.
- No se dispone de información sobre sesgos, alucinaciones en el sentido habitual (no aplica) ni restricciones específicas de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/MannLabs/alphanovo
- Repositorio de código: https://github.com/MannLabs/alphanovo
- Preprint: Lebedev, M., Hartout, P. et al. Revealing the hidden proteome with AlphaNovo. bioRxiv (2026). https://doi.org/10.64898/2026.12.17.774742
- GIF de overview: https://huggingface.co/MannLabs/alphanovo/resolve/main/assets/alphanovo_overview.gif
