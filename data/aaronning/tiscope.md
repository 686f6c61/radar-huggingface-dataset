# AaronNing/TISCOPE

## Resumen

TISCOPE es un modelo de aprendizaje de representaciones basado en grafos neuronales (graph neural network) para datos de transcriptomica espacial y omica espacial a nivel de celula individual. Lo desarrolla el usuario AaronNing y se publica en Hugging Face como un repositorio de checkpoints preentrenados junto con embeddings latentes a nivel de celula para dos atlas espaciales: un atlas de cerebro de raton (Figura 5 del manuscrito) y un atlas pan-cancer humano (Figura 6).

El modelo aborda el problema de integrar y representar datos de expresion genica con coordenadas espaciales en escalas masivas: el atlas de raton cubre 7.591.325 celulas totales con 5.417.441 celulas de referencia y 90 genes de entrada, mientras que el atlas pan-cancer humano alcanza 24.015.069 celulas totales con 12.922.353 celulas de referencia y 100 genes de entrada. En ambos casos la representacion latente tiene 10 dimensiones.

Su relevancia radica en que proporciona embeddings preentrenados listos para exploracion de atlas espaciales, mapeo de referencias y analisis de modulos tisulares, con pesos en PyTorch y embeddings en formato AnnData (`.h5ad`) accesibles via Scanpy. No es un modelo de lenguaje: es un modelo cientifico de representacion para bioinformatica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Graph neural network (GNN) para representacion de transcriptomica espacial |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es modelo de lenguaje; entrada = panel de genes + grafo espacial) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `model.pt`) |
| Idiomas soportados | en (etiqueta de idioma del repositorio; el modelo no procesa texto) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`model.pt`); embeddings en `.h5ad` (AnnData); lista de genes en `features.txt`; metadatos en `pairing.json` |

## Arquitectura y entrenamiento

La model card identifica el modelo como una graph neural network orientada a representation learning sobre datos de transcriptomica espacial y single-cell. Cada checkpoint se acompana de la lista ordenada de genes de entrada (`features.txt`), lo que fija el panel genetico esperado: 90 genes para el atlas de cerebro de raton y 100 genes para el atlas pan-cancer humano. La dimension latente de salida es de 10 en ambos casos.

El repositorio incluye dos variantes: el atlas de cerebro de raton (Fig. 5) con 5.417.441 celulas de referencia y 7.591.325 celulas totales, y el atlas pan-cancer humano (Fig. 6) con 12.922.353 celulas de referencia y 24.015.069 celulas totales. La model card indica que el modelo pan-cancer utiliza una implementacion especializada que soporta paneles geneticos heterogeneos, por lo que debe usarse la implementacion correspondiente y respetar el orden de genes de entrada. No se detallan en la informacion disponible el numero de tokens, la composicion del dataset de entrenamiento ni si hubo tecnicas de ajuste como RLHF o DPO (no aplicables a este tipo de modelo). Tampoco se especifican innovaciones como decodificacion especulativa o attention linear.

## Capacidades

- Generacion de embeddings latentes a nivel de celula (10 dimensiones) a partir de expresion genica y contexto espacial.
- Integracion de datos de transcriptomica espacial en grafos para representation learning.
- Mapeo de referencias (reference mapping) entre celulas y atlas preentrenados.
- Analisis de modulos tisulares (tissue module analysis) sobre los embeddings generados.
- Exploracion de atlas espaciales mediante coordenadas UMAP incluidas en los `.h5ad`.
- Soporte de paneles geneticos heterogeneos en la variante pan-cancer humana.
- Acceso a embeddings via Scanpy (`adata.obsm["latent"]`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Exploracion de atlas de cerebro de raton: cargar `figure5/embedding.h5ad` con Scanpy y visualizar el embedding latente coloreado por anotaciones (por ejemplo, `TM`) para identificar agrupaciones celulares y patrones espaciales en 7,5 millones de celulas.
- Mapeo de referencias en estudios propios: proyectar nuevas celulas sobre el espacio latente preentrenado usando la lista de genes de `features.txt` para asignar identidades celulares coherentes con el atlas de referencia.
- Analisis pan-cancer humano: emplear la variante de la Fig. 6 (24 millones de celulas, 100 genes) para estudiar heterogeneidad tumoral y modulos tisulares en paneles geneticos heterogeneos.
- Analisis de modulos tisulares: agrupar celulas en el espacio latente de 10 dimensiones para detectar modulos funcionales y comparar su distribucion entre condiciones o tejidos.
- Integracion de datos espaciales multi-muestra: combinar coordenadas espaciales y embeddings latentes para estudiar arquitectura tisular y vecindad celular en grafo.
- Reproduccion de analisis del manuscrito: utilizar los checkpoints y embeddings publicados para replicar las Figuras 5 y 6 del articulo TISCOPE con la implementacion del repositorio de codigo asociado.
- Desarrollo de pipelines bioinformaticos: integrar `model.pt` en flujos PyTorch para inferencia sobre nuevas matrices de expresion respetando el orden de genes de entrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 3,7 GB, lo que da una cota superior del espacio en disco de los checkpoints y embeddings, pero no se detalla el desglose por fichero ni el consumo en memoria durante la inferencia.
- GPU recomendadas: no disponible. Al ser un modelo PyTorch de grafos sobre millones de celulas, se espera que la inferencia a escala completa requiera GPU con memoria suficiente para el grafo y los lotes, pero no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables). El despliegue previsto es PyTorch con la implementacion del repositorio de codigo de TISCOPE y lectura de embeddings con Scanpy.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (GNN para transcriptomica espacial) ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. Al entrenarse sobre atlas especificos (cerebro de raton y pan-cancer humano), las representaciones pueden no generalizar a otros tejidos, especies o plataformas espaciales.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto; el riesgo es de proyecciones o agrupaciones erroneas en el espacio latente.
- Limitaciones de contexto o idioma: el modelo no procesa texto; la etiqueta de idioma `en` del repositorio no implica capacidades linguisticas. La entrada esta restringida a los paneles de 90 (raton) o 100 (humano) genes definidos en `features.txt`, y el orden de genes debe respetarse.
- Restricciones de licencia para uso comercial: la licencia no esta disponible en la informacion proporcionada; debe consultarse con el autor antes de cualquier uso comercial. La model card indica que los modelos y embeddings se proporcionan para fines de investigacion.
- Caveats para produccion: las matrices completas de expresion genica se excluyen del repositorio para reducir almacenamiento, por lo que no se puede reproducir el entrenamiento completo solo con los ficheros publicados. El modelo pan-cancer requiere una implementacion especializada para paneles geneticos heterogeneos. No se documentan versiones, metricas de validacion ni procesos de control de calidad en la model card.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria publica.

## Enlaces

- Hugging Face: https://huggingface.co/AaronNing/TISCOPE
- Repositorio de codigo TISCOPE: mencionado en la model card como "accompanying TISCOPE code repository", sin URL disponible en la informacion proporcionada.
- Publicacion TISCOPE: mencionada para citacion, sin DOI ni URL disponible en la informacion proporcionada.
