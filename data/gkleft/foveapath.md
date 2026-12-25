# gkleft/FoveaPath

## Resumen

FoveaPath es un modelo de extracción de características de imagen para patología computacional desarrollado por Bojingyun Ling (Shenzhen University) y publicado por el usuario gkleft. Se trata de un Vision Transformer pequeño (ViT-S/16, 22 millones de parámetros) entrenado desde cero con aprendizaje autosupervisado sobre 120 portaobjetos histopatológicos humanos multiórgano del conjunto HEST (159.422 parches, sin solapamiento en test). El modelo genera embeddings de parches de tejido orientados a tareas de transcriptómica espacial subcelular, como la reconstrucción de expresión génica a resolución de 8 µm sobre plataformas Visium HD y Xenium.

Su relevancia radica en una premisa de diseño poco habitual: fijar una rejilla física constante de 0,50 µm/px (1 token = 8×8 µm) y añadir mecanismos ligeros que permiten extrapolación cero-shot a magnificaciones no vistas. Con solo 22M de parámetros, el checkpoint B3 supera en decodificación espacial a modelos de 632M y 681M parámetros (Virchow2, UNI2-h) en la métrica Full112 a 8 µm, y muestra atención foveal emergente del token [CLS] hacia el centro de la imagen. El repositorio ocupa 0,4 GB e incluye cuatro checkpoints de una escalera causal de ablación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer ViT-S/16 con 4 tokens de registro (registers) |
| Parametros totales | 22 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 224×224 px con vista global 192×192 interna) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt), checkpoints de 82,8-85,0 MB |

## Arquitectura y entrenamiento

El backbone es un ViT-S/16 de 22M de parámetros con 4 tokens de registro, entrenado íntegramente desde cero (sin inicialización ImageNet ni preentrenamiento externo) durante 12.000 pasos con batch efectivo de 512 (4×128) sobre 120 portaobjetos HEST multiórgano y 159.422 parches, con `test_overlap_count = 0`. El motor autosupervisado combina NCE intra-portaobjeto al 80 %, DINO, iBOT y KoLeo.

Sobre ese backbone, FoveaPath introduce tres primitivas físicas. Primera: rejilla física constante de 0,50 µm/px con recorte entero exacto del `pos_embed` (error de warp 0,00e+00), desplazamiento dual de tokens para vista global (192×192 dentro de 224×224) y destilación con area-pooling de 0,50 a 0,875 µm/px, sin ver nunca vistas más finas que 0,50 µm/px. Segunda: desacoplamiento de subespacios macro/micro en proporción 15 %/85 %, con suelo de rango Gram Rényi-2 por portaobjeto sin SVD (r2 ≥ 40) y tope de fuga óptica 6D intra-portaobjeto del 2,5 %, dejando el subespacio macro exento de fuga para preservar morfología tisular y folículos de células B CD20. Tercera: `AdaLN(log mpp)` con inicialización a cero y paridad impar exacta (`f(-s) ≡ -f(+s)`, |γ| ≤ 0,5), que habilita la extrapolación cero-shot de magnificación con pesos congelados.

El repositorio incluye cuatro checkpoints con el mismo backbone y presupuesto de cómputo, formando una escalera causal: A (línea base con `RandomResizedCrop` de escala variable), B1 (solo rejilla constante alineada), B2 (rejilla constante + anti-colapso por subespacios 15/85) y B3 (FoveaPath completo, checkpoint por defecto).

## Capacidades

- Extracción de características de imagen para parches histopatológicos (pipeline `image-feature-extraction`).
- Decodificación espacial de expresión génica a 8 µm sobre Visium HD y Xenium, incluyendo generalización a órganos no vistos en entrenamiento.
- Atención foveal emergente: el token [CLS] concentra densidad 4,55× mayor en el centro que en la periferia (28,8 % en 32 µm centrales, 11,1 % en 16 µm centrales, 5,4× respecto a una distribución uniforme).
- Extrapolación cero-shot a magnificaciones más finas no vistas (consulta a mpp = 0,350 µm/px con pesos congelados).
- Robustez a colapso espectral mediante anti-colapso por subespacios (fuga óptica del 4,12 % en CRC y 2,26 % en ORION en el brazo B2).
- Entrada de imagen de 224×224 px con vista global interna de 192×192 px.
- No soporta tool calling, agentes, texto ni audio: es exclusivamente un codificador de imagen.

## Casos de uso

- Reconstrucción de expresión génica espacial sobre Visium HD y Xenium: se extraen embeddings por parche a 0,50 µm/px y se ajusta un decodificador por gen sobre los 484 genes evaluados, aprovechando la ventana de contexto espacial entre parches adyacentes de 8 µm.
- Generalización a órganos no vistos: en el conjunto 4-org `Full112` el checkpoint B3 obtiene 0,0608 frente a 0,0258 de Virchow2 y 0,0237 de UNI2-h, lo que permite desplegar un mismo codificador en tejidos sin datos etiquetados.
- Análisis de imágenes a magnificaciones heterogéneas: la rejilla física constante a 0,50 µm/px y el `AdaLN(log mpp)` de paridad impar permiten consultar el modelo a 0,350 µm/px sin reentrenar, con una mejora del 18,9 % en precisión `Zoom24` OOD (0,0533 → 0,0634, retención del 89,9 %).
- Pipelines de patología digital con presupuesto de memoria reducido: con 22M de parámetros (checkpoint de 85 MB), es viable procesar miles de parches por portaobjeto en GPU de consumo, frente a los 632M y 681M de modelos fundacionales de patología.
- Investigación sobre interpretabilidad de atención: la atención foveal emergente en [CLS] permite elevar la decodificación solo con CLS entre 6,1× y 10,7×, útil para estudiar qué regiones guían la representación global del parche.
- Ablaciones metodológicas reproducibles: los cuatro brazos A, B1, B2 y B3 permiten aislar el efecto de la rejilla constante, del anti-colapso y del `AdaLN(log mpp)` en experimentos de igual cómputo.
- Preentrenamiento base para tareas histopatológicas aguas abajo (clasificación de subtipos, segmentación de folículos CD20) partiendo del checkpoint B2 o B3.

## Benchmarks y rendimiento

Métricas de decodificación espacial a 8 µm sobre Xenium/Visium HD (n = 484 genes, Wilcoxon por pares). No se reportan MMLU, HumanEval ni GSM8K; son benchmarks de patología.

| Modelo (parámetros / portaobjetos) | Full112 4-org | Full112+224 4-org | Pos32 4-org | Zoomed24 4-org | Lung_Xen5k Full112 | Lung_Xen5k Zoom24 | Breast_Xen Full112 | Fuga Full112 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Virchow2_Orig (632M / 3M) | 0,0258 | 0,0291 | 0,0867 | 0,0830 | 0,0266 | 0,1443 | 0,0520 | 42,9 % |
| UNI2-h_Orig (681M / 350k) | 0,0237 | 0,0249 | 0,0740 | 0,0878 | 0,0270 | 0,1376 | 0,0373 | 26,6 % |
| Scratch-A (22M / 120) | 0,0143 | 0,0156 | 0,0614 | 0,0788 | 0,0338 | 0,1444 | 0,0056 | 31,6 % |
| Scratch-B1 (22M / 120) | 0,0174 | 0,0168 | 0,0576 | 0,0739 | 0,0388 | 0,1433 | 0,0097 | 18,6 % |
| Scratch-B2 (22M / 120) | 0,0111 | 0,0110 | 0,0530 | 0,0732 | 0,0377 | 0,1408 | -0,0091 | 17,2 % |
| FoveaPath B3 (22M / 120) | 0,0608 | 0,0571 | 0,0676 | 0,0854 | 0,1172 | 0,1593 | 0,0940 | 13,0 % |

- Mejora de 4,25× sobre Scratch-A en Full112 (P = 4,98e-38), 2,36× sobre Virchow2 (P = 1,89e-19) y 2,57× sobre UNI2-h (P = 6,43e-20).
- Mejor resultado global en `Lung_Xen5k Zoomed24` (0,1593; P = 7,09e-7 frente a Virchow2, P = 1,73e-7 frente a UNI2-h).
- Extrapolación cero-shot a 0,350 µm/px: +18,9 % en `Zoom24` (0,0533 → 0,0634, retención 89,9 %) con exponente de escalado α = 0,993.

## Requisitos de hardware

- Un checkpoint completo ocupa entre 82,8 y 85,0 MB en disco; el repositorio total ocupa 0,4 GB.
- Con 22M de parámetros, la inferencia cabe holgadamente en GPU de consumo: una RTX 4090 o RTX 3090 procesa lotes grandes de parches de 224×224 sin cuello de botella de VRAM (VRAM exacta por lote no disponible).
- GPU de datacenter (A100, H100) solo resultan necesarias para procesar portaobjetos completos a gran escala o para ajuste fino aguas abajo.
- Opciones de despliegue: el autor distribuye pesos PyTorch (.pt) y un módulo propio (`foveapath`) con utilidades `load_foveapath_checkpoint` y `normalize_imagenet_gpu`; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI. Se requiere `huggingface_hub` para la descarga.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Slides de entrenamiento | Full112 4-org | Zoomed24 4-org | Fuga Full112 | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---:|---|---|
| FoveaPath B3 | 22M | 120 | 0,0608 | 0,0854 | 13,0 % | Apache 2.0 | HF + GitHub + Zenodo |
| Virchow2 | 632M | 3M | 0,0258 | 0,0830 | 42,9 % | no disponible | referenciado en la card |
| UNI2-h | 681M | 350k | 0,0237 | 0,0878 | 26,6 % | no disponible | referenciado en la card |
| Scratch-A (control propio) | 22M | 120 | 0,0143 | 0,0788 | 31,6 % | Apache 2.0 | mismo repositorio |

La comparativa se establece sobre el benchmark de decodificación 8 µm del propio artículo; no se dispone de datos comparativos en otras tareas de patología ni de las licencias exactas de Virchow2 y UNI2-h en la información proporcionada.

## Limitaciones y advertencias

- El modelo no ha sido validado por pares ni cuenta con tracción comunitaria: 0 descargas y 0 likes en el momento de la consulta, con creación y actualización el mismo día.
- El entrenamiento procede de solo 120 portaobjetos HEST, muy por debajo de los 350k-3M de los modelos fundacionales comparados; el rendimiento en órganos, tinciones o scanners fuera de esa distribución es desconocido.
- En `Pos32` 4-org pierde frente a Virchow2 (0,0676 vs 0,0867) y en `Breast_Xen` su ventaja existe pero el margen depende de la métrica, por lo que el resultado no es uniforme en todas las tareas.
- La extrapolación a magnificaciones más finas funciona mediante `AdaLN(log mpp)` con pesos congelados, pero solo hay datos para 0,350 µm/px; no consta comportamiento validado fuera de ese rango.
- El modelo es un extractor de características: cualquier tarea predictiva requiere un cabezal o decodificador entrenado aguas abajo. No produce texto, diagnóstico ni interpretación clínica.
- Uso previsto exclusivamente de investigación: no se documentan validación regulatoria, aprobación clínica ni evaluación de sesgos en poblaciones de pacientes.
- La licencia Apache 2.0 permite uso comercial con atribución, pero no hay información sobre patentabilidad, términos de los datos HEST ni restricciones de redistribución de pesos derivados.
- La model card contiene secciones truncadas (bloque de código Quickstart incompleto, referencia a un DOI de Zenodo y a un repositorio de GitHub del autor); no se dispone de documentación completa verificada.

## Enlaces

- Hugging Face: https://huggingface.co/gkleft/FoveaPath
- GitHub del proyecto: https://github.com/lingbojingyun-lgtm/FoveaPath
- DOI Zenodo: https://doi.org/10.5281/zenodo.25637992
- Conjunto de datos HEST: https://huggingface.co/datasets/MahmoodLab/hest
- Licencia: https://opensource.org/licenses/Apache-2.0 (archivo LICENSE en el repositorio)
- Paper y blog: no disponible (referencia al artículo en la model card sin enlace directo)
