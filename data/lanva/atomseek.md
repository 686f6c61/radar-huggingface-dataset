# Lanva/AtomSeek

## Resumen

AtomSeek es un modelo de vision-lenguaje especializado en reconocimiento optico de estructuras quimicas (optical chemical structure recognition, OCSR). Desarrollado por Lanva, convierte una imagen recortada de una estructura molecular en un grafo molecular con posiciones (Mol-JSON) y, cuando la estructura es representable, devuelve tambien la cadena SMILES correspondiente. El grafo conserva etiquetas de nodo, coordenadas bidimensionales, 14 tipos de enlace y pertenencia a grupos de repeticion.

El paquete publico de inferencia corresponde al checkpoint EMA 969312, que emplea 256 consultas guiadas por mapas de calor (heatmap-guided queries) y admite hasta 256 nodos por imagen. Las entradas se redimensionan mantenimiento la relacion de aspecto con relleno hasta 384 x 384 pixeles RGB.

Es relevante porque cubre una tarea muy concreta del pipeline quimico-documental (digitalizacion de articulos, patentes y libros escaneados) con un formato de salida estructurado y verificable, en lugar de limitarse a generar texto libre. Su licencia de pesos no esta publicada en la ficha de Hugging Face y requiere contacto con el mantenedor para redistribucion o uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de image-to-text; 256 heatmap-guided queries, limite de 256 nodos por imagen; detalles del backbone no indicados) |
| Parametros totales | no disponible (tamano del repo: 59.4 GB, incluye pesos en safetensors) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no aplica (entrada: imagen RGB 384 x 384; salida: grafo de hasta 256 nodos) |
| Tipos de cuantizacion | no disponible (se menciona BF16 autocast para evaluacion interna y FP32 como ajuste por defecto de inferencia) |
| Idiomas soportados | no disponible (tarea no textual; salida en formato Mol-JSON y SMILES) |
| Licencia | no disponible en Hugging Face; el codigo se rige por la AtomSeek code license y los pesos tienen terminos separados (contactar con el mantenedor) |
| Formato de pesos | safetensors (`atomseek.safetensors`), con `model.json`, `characters.json`, `inference.json`, `metadata.json`, `release.json`, `compatibility.json` y `SHA256SUMS` |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo. Lo que si especifica es el mecanismo de salida: 256 consultas guiadas por mapas de calor que producen un grafo molecular posicionado, con un limite de 256 nodos por imagen. La entrada se preprocesa con redimensionado que preserva la relacion de aspecto y relleno hasta 384 x 384 pixeles RGB. El checkpoint publicado es el EMA 969312, una media exponencial de pesos (EMA) seleccionada entre los checkpoints Q256 inspeccionados por obtener la puntuacion estricta mas alta, con empates resueltos a favor del paso mas temprano.

No se publica informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La versión anterior documentada, EMA 814004, usaba 128 consultas guiadas por mapas de calor y un limite de 128 nodos, lo que indica una ampliacion de capacidad en la version Q256. El bundle excluye datos de entrenamiento y estados del optimizador. La evaluacion interna citada (WriteHard500) se realizo con autocast BF16 en CPU y el autor advierte explicitamente de que no establece precision sobre datos de test independientes ni con los ajustes FP32 por defecto.

## Capacidades

- Reconocimiento optico de estructuras quimicas (OCSR) a partir de una imagen recortada de una sola molecula.
- Generacion de Mol-JSON: grafo molecular posicionado con `symbols`, `coords`, `bonds` y `brackets` opcionales.
- Generacion de SMILES cuando la estructura es representable.
- Soporte de 14 tipos de enlace y pertenencia a grupos de repeticion (repeat-group membership).
- Conservacion de coordenadas bidimensionales de los atomos.
- Campo `raw_mol_json` con el grafo previo al postprocesado y `mol_json` con el grafo limpio.
- Inferencia en CPU y GPU mediante la implementacion de referencia en PyTorch.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision general fuera del dominio quimico ni modo de razonamiento (etiquetas think).

## Casos de uso

- Digitalizacion de articulos cientificos: extraer las estructuras de las figuras de un PDF escaneado y convertirlas en Mol-JSON para reconstruir tablas de compuestos comparables entre publicaciones. El limite de 256 nodos cubre la mayoria de moleculas organicas pequenas y medianas.
- Procesamiento de patentes quimicas: convertir imagenes de Markush o de estructuras con grupos de repeticion en grafos con pertenencia a brackets, lo que permite indexar reivindicaciones por subestructura.
- Construccion de bases de datos internas: poblar un repositorio de moleculas con SMILES derivados automaticamente de imagenes de catalogo, reduciendo la transcripcion manual.
- Verificacion cruzada de SMILES: usar el grafo Mol-JSON (con coordenadas y tipos de enlace) como fuente de verdad para validar SMILES introducidos manualmente o por otro sistema.
- Integracion en pipelines ELN/LIMS: convertir fotos o capturas de cuadernos de laboratorio en registros estructurados con atomos y enlaces etiquetados.
- Extraccion de conjuntos de datos para entrenamiento: generar pares imagen-grafo a escala para entrenar o evaluar otros modelos de OCSR.
- Revision de literatura asistida: preprocesar figuras de revisiones para detectar estructuras repetidas o comparar esqueletos entre articulos.

## Benchmarks y rendimiento

Los unicos datos publicados son los del monitor interno WriteHard500, medidos con autocast BF16 en CPU y sobre un conjunto interno del autor:

| Metrica | EMA 969312 (Q256) |
|---|---|
| WriteHard500 strict matches | 482/500 (96.4%) |
| WriteHard500 Soft15 matches | 488/500 (97.6%) |

Estos resultados no constituyen una evaluacion sobre datos de test independientes y no se han medido con los ajustes FP32 de inferencia por defecto. No se han publicado resultados de benchmarks estandar (por ejemplo, USPTO, JPO, CLEF-IP, MMLU, HumanEval o GSM8K) en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 59.4 GB, por lo que el almacenamiento necesario para el snapshot completo (pesos y ficheros auxiliares) es de decenas de gigabytes; conviene descargar solo la revision `mol-json-q256-ema969312`.
- La model card muestra un ejemplo de inferencia en CPU (`--device cpu`), lo que indica que el modelo puede ejecutarse sin GPU, aunque no se publican latencias ni throughput.
- No se indica VRAM estimada para inferencia ni el tamano exacto en parametros, por lo que no es posible calcular con precision los requisitos de memoria; con un repo de 59.4 GB de pesos en safetensors, la inferencia en precision completa requiere una GPU con memoria considerable (posiblemente varios aceleradores o un A100/H100 de 80 GB) y no se garantiza que quepa en GPU de consumo como la RTX 4090.
- Opciones de despliegue: la implementacion de referencia en Python del repositorio de GitHub (linea de comandos `atomseek predict` y API `Predictor` en `atomseek.inference`) con PyTorch. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de arquitectura suficientes en la informacion proporcionada para establecer una comparativa numerica con modelos OCSR alternativos (como DECIMER, MolScribe o SwinOCSR). No obstante, se puede comparar a nivel de especificaciones publicadas:

| Modelo | Parametros | Limite de nodos / salida | Licencia | Disponibilidad |
|---|---|---|---|---|
| AtomSeek (EMA 969312) | no disponible | 256 nodos; Mol-JSON con coordenadas, 14 tipos de enlace, repeat groups y SMILES | Pesos con terminos separados, no publicados | Hugging Face (`Lanva/AtomSeek`) + GitHub |
| DECIMER / MolScribe / SwinOCSR | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las metricas publicadas (96.4% estricto, 97.6% Soft15) provienen de un monitor interno del autor y se midieron con BF16 en CPU; no validan el comportamiento sobre datos externos ni con FP32 por defecto.
- Limite de 256 nodos por imagen; estructuras mas grandes no se cubren en esta version (la version legacy EMA 814004 tenia un limite de 128 nodos).
- Requiere imagenes recortadas de una unica molecula; no se documenta comportamiento con imagenes con varias moleculas, tablas o ruido de escaneo severo.
- No se publica informacion sobre sesgos, idiomas, ni comportamiento con estructuras quimicas inusuales o mal representadas.
- Riesgo de alucinacion: al ser un modelo generativo de grafos y SMILES, puede producir estructuras sintacticamente validas pero incorrectas en imagenes ambiguas; conviene validar con quimica computacional o verificacion estructural.
- Restricciones de licencia: la licencia de los pesos no esta publicada en Hugging Face; el uso comercial o la redistribucion requiere contactar con el mantenedor. El bundle excluye datos de entrenamiento y estados del optimizador.
- Compatibilidad de pesos: debe usarse `inference.json` incluido en esta release; la configuracion legacy EMA 814004 (128 queries, 128 nodos) no es compatible con este checkpoint.
- Verificacion de integridad: SHA-256 de los pesos `5041c8fa1da513a03eda1bcc69e0ca39fc9b871679a63ac9a0f70d358a60b09a`.

## Enlaces

- Hugging Face: https://huggingface.co/Lanva/AtomSeek
- Repositorio GitHub: https://github.com/LHH90538/AtomSeek
- Instalacion: https://github.com/LHH90538/AtomSeek#install
- Compatibilidad de pesos: https://github.com/LHH90538/AtomSeek/blob/main/docs/weights.md
- Documentacion en chino: https://github.com/LHH90538/AtomSeek/blob/main/docs/README.zh-CN.md
- Especificacion de Mol-JSON: https://github.com/LHH90538/AtomSeek/blob/main/docs/data-format.md
- Licencia del codigo: https://github.com/LHH90538/AtomSeek/blob/main/LICENSE
- Mantenedor: https://github.com/LHH90538
- Commit de la implementacion verificada: https://github.com/LHH90538/AtomSeek/tree/4d50c1bb99f2c0b7f81613243e17cad0325dd88e
