# mst-sg/MST-BRepA-v5-MechAware

## Resumen

MST-BRepA v5-MechAware es un modelo fundacional de grafos geometricos disenado para trabajar directamente sobre representaciones de frontera (B-Rep) nativas de CAD 3D, en lugar de mallas triangulares, nubes de puntos o vóxeles. Lo desarrolla Moore Solution Technology Pte. Ltd. (MST), con sede en Singapur. El problema que resuelve es el de procesar geometria CAD manufacturera exacta (planos analiticos, cilindros, conos, toros, superficies NURBS, ejes de taladro, roscas) sin perder tolerancias ni imposibilitar la reconstruccion parametrica.

El modelo opera sobre grafos de adyacencia de caras B-Rep de OpenCASCADE con hasta 512 caras, combinando un codificador dual MAE geometrico y topologico con primitivas fisicas mecanicas (20 dimensiones por nodo y 12 por arista, incluyendo indicadores ISO 286, SEMI F78, angulos diedros con signo y coaxialidad de 0,5 mm). Con 26,02 millones de parametros y aproximadamente 104 MB de pesos, esta disenado para inferencia en CPU pura (1,3 GB de RAM, 757-776 ms por solido), lo que lo hace relevante para entornos industriales y despliegues aislados sin GPU.

Se publica bajo licencia propietaria `mst-commercial-api`: los pesos no se distribuyen abiertamente, sino mediante API de inferencia en CPU y contenedores Docker para empresas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Graph neural network sobre grafos de adyacencia de caras B-Rep (OpenCASCADE), con codificador dual MAE geometrico y topologico y primitivas fisicas mecanicas (20-D nodo, 12-D arista) |
| Parametros totales | 26,02 millones |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el grafo de entrada soporta hasta 512 caras B-Rep) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | mst-commercial-api (propietaria, via LICENSE) |
| Formato de pesos | no disponible (acceso por API CPU y Docker aislado; pesos no publicados) |

## Arquitectura y entrenamiento

MST-BRepA v5-MechAware es un modelo de aprendizaje profundo geometrico (geometric deep learning) especializado en grafos de caras B-Rep. En lugar de codificar una representacion teselada, cada solido se representa como un grafo de adyacencia de caras de hasta 512 elementos, extraido directamente de OpenCASCADE. El encoder combina dos ramas de tipo masked autoencoder (MAE) con escalado consciente de la escala geometrica, una para la informacion geometrica y otra para la topologica. Ademas, cada nodo incorpora un vector de 20 dimensiones y cada arista un vector de 12 dimensiones con primitivas fisicas de ingenieria mecanica: conformidad ISO 286, cotas de puerto SEMI F78 (1.125" y 1.500"), funciones RBF de proximidad a taladros VCR, angulos diedros con signo e indicadores de ortogonalidad y coaxialidad de 0,5 mm.

El modelo se preentrena sobre 93.386 solidos B-Rep, que incluyen 10.029 piezas anonimizadas de PDM industrial semiconductor y electrico, cubriendo 8.321 topologias unicas. No se indica en la informacion disponible si hubo etapas de RLHF o DPO, ni el numero total de tokens (en este dominio no aplica el concepto de tokens textuales). El modelo forma parte de una serie iterativa que pasa por v2 y v4 hasta v5, con mejoras documentadas en mIoU sobre tareas de segmentacion y clasificacion de caracteristicas mecanicas.

## Capacidades

- Segmentacion de caras B-Rep en caracteristicas de mecanizado (taladros, bolsillos, ranuras, chaflanes, redondeos, roscas).
- Reconocimiento de caracteristicas CNC con 8 clases y 99,67% mIoU en el benchmark reportado.
- Identificacion automatica industrial de 20 clases sin usar nombre de fichero, con 84,27% Top-1 y 95,68% Top-3.
- Generacion de arbol de operaciones editable para SOLIDWORKS 2024 SP5 (.bas) a partir de STEP neutro.
- Analisis DFM para mecanizado CNC: avisos de relacion L/D en taladros profundos, paredes finas, accesibilidad de redondeos internos y recomendaciones de montaje en 3 y 5 ejes.
- Huella geometrica 3D para deduplicacion en PDM/PLM (0,07 ms por consulta, indice float16 de 9,85 MB).
- Trabajo con STEP, 3D DWG y modelos de SOLIDWORKS 2024 SP5 (macros .bas).
- Funcionamiento en CPU pura sin GPU, con despliegue en contenedores Docker.
- Integracion MCP (Model Context Protocol) mediante el servidor `mst-cad-mcp` v0.3.0.
- Soporte de ingesta de diagramas P&ID semiconductor para ensamblajes de gas box 3D (flujo en produccion documentado).

## Casos de uso

- Reconstruccion parametrica de STEP neutros: el modelo recupera bocetos, extrusiones, bolsillos, taladros y redondeos y genera una macro `.bas` que se ejecuta en SOLIDWORKS 2024 SP5; es adecuado porque opera directamente sobre B-Rep y conserva cotas exactas.
- Preverificacion DFM antes de enviar a taller: detecta sobre la propia geometria B-Rep taladros con relacion L/D excesiva, paredes finas y redondeos internos inaccesibles, lo que permite corregir el diseno antes de emitir orden de mecanizado.
- Deduplicacion de piezas en almacen PDM/PLM: con huella geometrica de 0,07 ms por consulta sobre indices float16 de 9,85 MB, permite detectar duplicados o casi duplicados entre 10.000+ piezas ignorando nombre, rotacion y traslacion.
- Clasificacion automatica de piezas en bibliotecas industriales sin nombre fichero: clasifica en 20 clases con 84,27% Top-1 y 95,68% Top-3 a partir solo de la geometria 3D, util para catalogacion masiva.
- Reconocimiento de caracteristicas para CAM: segmenta caras en categorias CNC (taladros, bolsillos, ranuras, chaflanes, redondeos, roscas) y se integra como paso previo a la generacion de trayectorias.
- Integracion en flujos agenticos MCP: el servidor `mst-cad-mcp` v0.3.0 permite llamar a las funciones del modelo desde asistentes basados en MCP para auditar STEP en lote o responder consultas sobre partes.
- Auditoria fuera de linea en entornos aislados: el CLI de auditoria STEP y el contenedor Docker permiten ejecutar todos los flujos en 1,3 GB de RAM sobre CPU estandar, sin salida a internet.
- Trazabilidad en industria semiconductora: a partir de P&ID, el modelo asiste en la generacion de ensamblajes 3D de gas box, usando las convenciones SEMI F78 (1.125"/1.500") ya codificadas en las primitivas fisicas.

## Benchmarks y rendimiento

Resultados en holdout ciego con `seed=42` y sin fuga de datos:

| Tarea | MST-BRepA v5 | Baseline de referencia | Notas |
|---|---:|---:|---|
| Puerto 3D PDM y plano de sellado (512 caras reales) | 83,95% mIoU / 92,47% FaceAcc | 75,77% (v2) -> 82,05% (v4) | 2%: 67,45 · 10%: 69,18 · 25%: 77,07 mIoU |
| Segmentacion few-shot 1% MFCAD | 95,75% mIoU | 67,58% (TUM/Siemens BRepA) | +28,17 puntos |
| Segmentacion 10% MFCAD | 99,87% mIoU | 91,24% (TUM/Siemens BRepA) | Recuperacion casi saturada |
| Reconocimiento de caracteristicas CNC (8 clases) | 99,67% mIoU | no disponible | Taladros, bolsillos, ranuras, chaflanes, redondeos, roscas |
| Auto-ID industrial 20 clases sin nombre | 84,27% Top-1 / 91,44% family / 95,68% Top-3 | 76,38% Macro-F1 | 5.783 topologias unicas, solo geometria 3D |
| Deduplicacion por huella 3D en CPU | 0,07 ms/consulta | indice float16 de 9,85 MB | 37,57% redundancia sobre 5.452 ejemplares PDM |
| Rebuild SOLIDWORKS 2024 SP5 (Rev 32.5.0) | 4/4 sin errores rojos / 102/117 (87,2%) | no disponible | IGS 12/12 · MFC 10/10 · CTC-02 49/51 · FTC-10 31/44 |

## Requisitos de hardware

- Inferencia en CPU pura, sin GPU: 1,3 GB de RAM.
- Latencia end-to-end: 757-776 ms por solido en servidores estandar.
- Tamano de pesos: aproximadamente 104 MB (26,02M parametros).
- Deduplicacion PDM: 0,07 ms por consulta con indice float16 de 9,85 MB.
- No requiere GPU dedicada; el modelo cabe en cualquier portatil o servidor moderno.
- Despliegue mediante API de inferencia CPU (app.mst-us.ai), contenedor Docker aislado, CLI de auditoria STEP y servidor MCP (`mst-cad-mcp` v0.3.0).
- No se especifican cifras de throughput agregado por servidor en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento MFCAD 1% | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| MST-BRepA v5-MechAware | 26,02M | Grafo B-Rep hasta 512 caras | 95,75% mIoU | mst-commercial-api (propietaria) | API CPU y Docker; pesos no publicos |
| TUM/Siemens BRepA | no disponible | B-Rep | 67,58% mIoU | no disponible | Referencia academica |
| UV-Net / BRepNet (referencias) | no disponible | B-Rep | no disponible | no disponible | Publicaciones academicas |
| MST-BRepA v2 | no disponible | B-Rep | 75,77% (en tarea PDM) | mst-commercial-api | Iteracion previa |

## Limitaciones y advertencias

- Los pesos son propietarios y solo se sirven por API o mediante Docker corporativo; no es posible descargar checkpoints para uso local modificado.
- La licencia `mst-commercial-api` restringe el uso comercial a los terminos del contrato; consultar `LICENSE` antes de cualquier despliegue en produccion.
- El modelo solo soporta ingles en las etiquetas de idioma del repositorio; el dominio funcional es CAD y mecanizado, no lenguaje natural general.
- Entrada limitada a grafos B-Rep de hasta 512 caras; solidos mas grandes requieren particion o preprocesado.
- Riesgo de errores en reconocimiento de caracteristicas atipicas o topologias fuera de las 8.321 vistas en preentrenamiento (84,27% Top-1 en 20 clases implica aproximadamente un 16% de fallos en la tarea mas dificil).
- El rebuild en SOLIDWORKS 2024 SP5 alcanza 102/117 (87,2%), por lo que queda aproximadamente un 13% de features no reconstruidas; conviene validacion manual.
- El rendimiento de 0,07 ms/consulta en deduplicacion depende del indice float16 precalculado y del hardware; no se garantiza latencia identica en otros entornos.
- No se han publicado resultados de benchmarks en la informacion disponible sobre tareas fuera del dominio CAD (vision natural, texto, codigo, matematicas).
- Dependencia de OpenCASCADE y del ecosistema SOLIDWORKS/P&ID del vendedor para algunos flujos.

## Enlaces

- Hugging Face: https://huggingface.co/mst-sg/MST-BRepA-v5-MechAware
- Sitio web del fabricante: https://mst-us.ai
- API de inferencia en CPU: https://app.mst-us.ai
- Informe tecnico (PDF): https://app.mst-us.ai/benchmarks/brepa-v3/MST-BRepA_v5-MechAware_Technical_Report.pdf
- Benchmarks en vivo: https://app.mst-us.ai/benchmarks/mst-brepa-v3
- Demo STEP a arbol de operaciones SOLIDWORKS: https://app.mst-us.ai/step-to-feature-tree
- Demo de deduplicacion PDM 3D: https://app.mst-us.ai/pdm-duplicate-search
- Repositorio de benchmark (release v1.1.0): https://github.com/mst-sg/mst-brepa-benchmark/releases/tag/v1.1.0
- Repositorio MCP Server (v0.3.0): https://github.com/mst-sg/mst-cad-mcp
- DOI Zenodo: https://doi.org/10.5281/zenodo.25472231
- Chequeo DFM CNC en vivo: https://app.mst-us.ai/step-to-feature-tree/cnc-dfm-check
