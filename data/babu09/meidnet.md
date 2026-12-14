# Babu09/MEIDNet

## Resumen

MEIDNet (Multimodal Equivariant Inverse Design Network) es un modelo generativo para el diseño inverso de materiales cristalinos, desarrollado por A. Babu y colaboradores (R. A. Gouvêa, P. Vandergheynst, G.-M. Rignanese) y publicado en *npj Computational Materials* en 2026. El modelo resuelve el problema de proponer estructuras cristalinas que satisfagan un conjunto de propiedades objetivo, en lugar de predecir propiedades a partir de una estructura dada. Está especializado en perovskitas del conjunto de datos Perov-5.

La arquitectura combina un codificador de grafos equivariante para la estructura cristalina con un MLP para las propiedades escalares, alineados de forma contrastiva (estilo CLIP) en un espacio latente compartido de 128 dimensiones. El modelo es extremadamente compacto: cada checkpoint ocupa 2,8 MB y contiene aproximadamente 0,7 millones de parámetros, por lo que se ejecuta en la CPU de un portátil.

Su relevancia radica en que demuestra que un modelo de este tamaño, con un diseño cuidadoso del espacio latente y reglas químicas explícitas, puede generar candidatos estables, únicos y novedosos en un dominio científico. El paquete incluye además un cribado de estabilidad basado en MACE y una interfaz web (MEIDNet Prism) para entrenar y generar candidatos sin instalación local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder dual multimodal: codificador de grafos equivariante (estructura) + MLP (propiedades), alineados contrastivamente en un espacio latente de 128 dimensiones con fusión temprana |
| Parametros totales | ~0,7 M (2,8 MB por checkpoint) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de hasta 20 átomos por celda) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch `.pth` en precisión nativa) |
| Idiomas soportados | en (inglés; la salida son estructuras cristalinas y propiedades numéricas) |
| Licencia | MIT |
| Formato de pesos | `.pth` (PyTorch); configuración en `.yaml` |

## Arquitectura y entrenamiento

MEIDNet es un autoencoder dual con alineamiento contrastivo. Un codificador de grafos equivariante procesa la estructura cristalina (hasta 20 átomos por celda) y un MLP procesa las propiedades escalares objetivo, en este caso la banda prohibida directa (`dir_gap`, en eV) y la entalpía de formación (`heat_all`, en eV/átomo). Ambos codificadores se alinean de forma contrastiva, al estilo CLIP, en un único espacio latente de 128 dimensiones; el latente conjunto se obtiene como media de los dos (fusión temprana). Los decodificadores reconstruyen tanto la estructura como las propiedades.

El modelo de producción del artículo (`dual_autoencoder_clip_earlyfusion_propertyaware_2k.pth`) se entrenó durante 2000 épocas, con un calentamiento contrastivo a lo largo de las primeras 1200 épocas, y utiliza decodificación property-aware. El entrenamiento se realizó sobre Perov-5 con el split de CDVAE (11 356 estructuras de entrenamiento), con cobertura de óxidos, nitruros, fluoruros, sulfuros y sus mezclas. El repositorio incluye además dos ablaciones: la misma arquitectura con entrenamiento más corto y una variante sin decodificación property-aware. Para el diseño inverso, el modelo parte del latente de las propiedades objetivo, optimiza una población de latentes, decodifica cada uno en un elemento por sitio del prototipo, filtra los candidatos que cumplen todas las reglas químicas y los ordena por cercanía al objetivo.

## Capacidades

- Diseño inverso de estructuras cristalinas a partir de propiedades escalares objetivo (banda prohibida y entalpía de formación en la configuración de Perov-5).
- Codificación de estructuras cristalinas en formato CIF y de propiedades numéricas en un espacio latente compartido.
- Generación de candidatos con un elemento por sitio de un prototipo de familia material (ABX3 cúbico), respetando reglas de valencia y estados de oxidación.
- Cribado de estabilidad, unicidad y novedad de los candidatos mediante un módulo basado en MACE incluido en el paquete.
- Predicción de propiedades y evaluación de representaciones sobre el split de test de Perov-5.
- Entrenamiento en el navegador con tablas propias a través de MEIDNet Prism Studio.
- Generación de informes HTML en lenguaje natural a partir de una campaña de diseño inverso.

## Casos de uso

- Descubrimiento de perovskitas con banda prohibida objetivo: se fija el `dir_gap` deseado y el modelo propone estructuras ABX3 candidatas, que después se validan con DFT; es adecuado porque el espacio latente alinea estructura y propiedades y permite buscar directamente en el espacio de propiedades.
- Cribado previo a cálculos DFT costosos: el modelo genera y filtra candidatos con el módulo MACE antes de lanzar cálculos de primeros principios, reduciendo el número de estructuras que llegan a la cola de cálculo.
- Exploración de familias químicas alternativas: sustituyendo el fichero de familia (`perovskite_abx3.yaml`) por otro con sitios, elementos y reglas distintas, se reutiliza el flujo de diseño inverso para otras familias.
- Docencia y prototipado en ciencia de materiales: al ejecutarse en CPU de portátil y con un checkpoint de 2,8 MB, permite montar talleres y demostraciones interactivas sin infraestructura GPU.
- Investigación en representaciones multimodales: el alineamiento contrastivo estructura-propiedad sirve como banco de pruebas para estudiar espacios latentes conjuntos en dominios científicos.
- Integración en pipelines de descubrimiento con datos propios: la interfaz Studio permite subir una tabla de estructuras y propiedades y entrenar un modelo específico del dominio en el navegador.
- Generación de informes de campaña para revisión experimental: el comando `meidnet generate` produce un informe HTML con los candidatos y su justificación, útil para priorizar síntesis en laboratorio.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente en la información disponible):

| Metrica | Valor | Conjunto |
|---|---|---|
| Similitud coseno entre latentes de estructura y propiedad del mismo material | 0,97 | Perov-5 (split CDVAE) |
| Distancia L2 entre esos latentes | 0,24 | Perov-5 (split CDVAE) |
| Tasa stable-unique-novel de candidatos generados | 0,136 (19 de 140) | Perov-5 (split CDVAE) |

Configuración evaluada: early fusion + curriculum, 2000 épocas. Fuente citada: *npj Computational Materials* (2026).

## Requisitos de hardware

- Inferencia en CPU: el checkpoint de 2,8 MB y ~0,7 M de parámetros se ejecuta en la CPU de un portátil sin GPU.
- VRAM estimada: no disponible; por el tamaño del modelo, la inferencia no requiere GPU dedicada.
- GPU recomendadas: no aplica para inferencia; para el módulo de cribado basado en MACE puede ser útil una GPU de consumo, aunque no se especifica en la información disponible.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU.
- Opciones de despliegue: paquete Python `meidnet` (instalación desde GitHub), comandos `meidnet demo`, `meidnet generate` y `meidnet studio`, y la aplicación web MEIDNet Prism alojada en Hugging Face Spaces.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MEIDNet | ~0,7 M | Hasta 20 átomos por celda | Diseño inverso de cristales (Perov-5) | MIT | Hugging Face, GitHub, demo web |
| CDVAE | no disponible | no disponible | Generación de estructuras cristalinas | no disponible | no disponible |
| MACE | no disponible | no disponible | Potencial interatómico / cribado de estabilidad | no disponible | no disponible |

No se dispone en la información proporcionada de cifras comparativas de rendimiento frente a CDVAE u otras alternativas; la model card remite a la página de benchmarks de Perov-5 para los leaderboards con baselines.

## Limitaciones y advertencias

- Los candidatos generados son propuestas; deben confirmarse mediante DFT o experimento antes de cualquier uso científico o industrial.
- Cobertura química limitada al conjunto Perov-5: óxidos, nitruros, fluoruros, sulfuros y mezclas. Las predicciones para elementos ausentes (por ejemplo Cl, Br, I y la mayoría de lantánidos) son extrapolaciones, tal como advierte la propia documentación.
- El modelo está especializado en la familia ABX3 cúbica definida en `perovskite_abx3.yaml`; su uso fuera de esa familia requiere configuración y probablemente reentrenamiento.
- Los resultados de benchmarks están declarados por el autor y no verificados de forma independiente en la información disponible.
- El modelo no es un modelo de lenguaje: no procesa texto libre ni mantiene conversaciones; la etiqueta de idioma `en` se refiere al idioma de la documentación e informes.
- Riesgo de sesgo derivado de la distribución de Perov-5, que puede sobrerrepresentar ciertas combinaciones de elementos y estados de oxidación.
- La licencia MIT permite uso comercial, pero no se ofrece ninguna garantía sobre la validez física de las estructuras generadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Babu09/MEIDNet
- Demo interactiva (MEIDNet Prism Studio): https://babu09-meidnet.hf.space/studio/
- Documentación: https://babu09-meidnet.hf.space/docs/
- Benchmarks Perov-5: https://babu09-meidnet.hf.space/docs/benchmarks/perov5.html
- Guía para contribuir benchmarks: https://babu09-meidnet.hf.space/docs/community/contribute.html
- Cuadernos de Colab: https://babu09-meidnet.hf.space/docs/start/colab.html
- Código en GitHub: https://github.com/ABnano/MEIDNet
- Artículo (npj Computational Materials): https://doi.org/10.1038/s41524-026-02153-3
- Preprint en arXiv: https://arxiv.org/abs/2601.22009
