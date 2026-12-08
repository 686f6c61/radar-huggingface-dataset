# fastforks/megaflow-fp16

## Resumen

megaflow-fp16 es una conversión a float16 del modelo Kristen-Z/MegaFlow, publicada por el proyecto fastforks. No se trata de un modelo nuevo ni de un reentrenamiento: es el mismo conjunto de pesos del modelo base, recuantizado de float32 a float16 para reducir a la mitad el espacio en disco (de 3745,0 MB a 1877,7 MB) y, presumiblemente, el uso de memoria en inferencia. La conversión es determinista y verificada tensor a tensor contra el original.

El modelo base MegaFlow, desarrollado por Kristen-Z, se distribuye bajo licencia Apache-2.0 y emplea una arquitectura de tipo "flow" (según la etiqueta del repositorio), si bien la model card no detalla la arquitectura interna, el número de parámetros ni la longitud de contexto. El tamaño del checkpoint en float32 (unos 3,7 GB) sugiere un modelo del orden de 1800 millones de parámetros en float16, aunque este dato no se confirma explícitamente.

La relevancia de esta ficha es limitada pero concreta: sirve a desarrolladores que quieran ejecutar MegaFlow en float16 sobre CUDA sin realizar la conversión ellos mismos, con la garantía de que la salida es idéntica a la del modelo original dentro de los márgenes de tolerancia documentados. La información pública disponible sobre el modelo base es escasa, por lo que muchos campos de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | tipo "flow" (etiqueta del repo); detalle interno no disponible |
| Parametros totales | no disponible (checkpoint float32 de 3745,0 MB; float16 de 1877,7 MB) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16 (esta version); original en float32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`megaflow-fp16.safetensors`, 1877682056 bytes, SHA-256 `ca938800219affa6383e0463e920d6107335f88179ef39fbecc65cb1bdda2485`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base MegaFlow más allá de la etiqueta "flow". No se especifican el número de capas, la dimensión oculta, el mecanismo de atención ni si se trata de un transformer, un modelo de flujo o una arquitectura híbrida. Tampoco hay información sobre el dataset de entrenamiento, el número de tokens, ni sobre si se aplicaron técnicas de RLHF, DPO u otras fases de alineación.

Lo que sí está documentado con precisión es el proceso de conversión. fastforks convierte cada valor float32 a float16 mediante redondeo, pero mantiene en float32 un subconjunto de tensores: estadísticas de normalización, embeddings de posición y de tokens, tensores 0-d y 1-d, y cualquier matriz que float16 alteraría de forma apreciable (valores absolutos superiores a 65504 o error relativo superior a 1e-3). En total, 367 de 1439 tensores flotantes quedan en float16. Los nombres de claves, las formas y los tensores enteros no cambian. El script de conversión (`convert_fp16.py`, commit `0b15f09b9`) es determinista.

La verificación se realizó cargando el archivo en float16 sobre CUDA con una NVIDIA GeForce RTX 5060 Ti y torch 2.14.1+cu130, comparando cada tensor retenido por el runner (parámetros, buffers y copias de kernels plegadas y reempaquetadas) en modo portable y en modo kernels. En ambos modos los tensores son byte a byte idénticos a los que produciría la conversión del original, y el test golden del modelo pasa con los mismos errores medios y máximos que el original (portable: 0,000927 / 0,002627; kernels: 0,001964 / 0,006266, con límites de 0,003 / 0,008).

## Capacidades

- No se documentan capacidades específicas del modelo base en la información disponible.
- No hay indicios de soporte de tool calling ni de function calling.
- No hay indicios de soporte de agentes ni de razonamiento multi-paso.
- No se especifican capacidades multilingües.
- No se documentan modos especiales (thinking, visión, audio).
- La única capacidad verificable es la de ejecución en float16 sobre CUDA con resultados idénticos al original dentro de las tolerancias indicadas.

## Casos de uso

- Ejecución de MegaFlow en float16 sobre CUDA: usar este archivo directamente cuando el runner de fastforks opera en modo fp16, evitando tener que convertir el checkpoint float32 original.
- Reducción de huella en disco: desplegar el modelo en entornos con almacenamiento limitado, ya que ocupa 1877,7 MB frente a los 3745,0 MB del original.
- Reproducibilidad de experimentos: al ser una conversión determinista y verificada, sirve como referencia estable para comparar salidas frente al modelo base.
- Integración en pipelines con `load_state_dict`: sin fastforks, el archivo es un safetensors estándar cuyos tensores float16 se convierten al dtype del modelo al cargar.
- Validación de conversiones: el script y los tests documentados permiten replicar el proceso para otros checkpoints del mismo autor.
- Distribución de pesos en entornos con ancho de banda limitado: la mitad de tamaño facilita la descarga y el almacenamiento en caché local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica documentada es el error de la conversión frente al original:

| Modo | Error medio / máximo (este archivo) | Error medio / máximo (original) | Salida frente al original | Resultado |
|---|---|---|---|---|
| portable | flow: 0,000927 / 0,002627 (límite 0,003 / 0,008) | flow: 0,000927 / 0,002627 (límite 0,003 / 0,008) | idéntica | PASS |
| kernels | flow: 0,001964 / 0,006266 (límite 0,003 / 0,008) | flow: 0,001964 / 0,006266 (límite 0,003 / 0,008) | idéntica | PASS |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el checkpoint float16 ocupa 1877,7 MB, por lo que se necesita al menos esa cantidad más memoria para activaciones y buffers.
- GPU recomendadas: no disponible; la verificación se hizo en una NVIDIA GeForce RTX 5060 Ti.
- Cabe en GPU de consumo: probablemente sí en tarjetas con 8 GB o más de VRAM, aunque no está confirmado por el autor.
- Opciones de despliegue: runner de fastforks (modo fp16 sobre CUDA) o carga estándar de safetensors mediante `load_state_dict`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría ni datos de rendimiento que permitan establecer una comparación rigurosa.

## Limitaciones y advertencias

- La información sobre el modelo base (arquitectura, parámetros, contexto, idiomas, capacidades) es muy escasa; no debe asumirse ningún comportamiento no documentado.
- La conversión a float16 puede introducir diferencias numéricas en tensores no retenidos en float32; el autor documenta que la salida es idéntica dentro de las tolerancias, pero no se garantiza para todos los usos.
- El repositorio no tiene descargas ni likes en el momento de la consulta, lo que limita la validación por parte de la comunidad.
- fastforks no está afiliado a los autores del modelo base; los derechos de autor permanecen con Kristen-Z.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar la model card del modelo base para condiciones adicionales.
- No hay información sobre sesgos, riesgo de alucinación ni limitaciones idiomáticas del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/megaflow-fp16
- Modelo base: https://huggingface.co/Kristen-Z/MegaFlow
- Revisión concreta del modelo base: https://huggingface.co/Kristen-Z/MegaFlow/tree/b4c5c33800b8fa88e047d2eb70ae74b0feca606d
- Repositorio fastforks: https://github.com/kleinicke/fastforks
