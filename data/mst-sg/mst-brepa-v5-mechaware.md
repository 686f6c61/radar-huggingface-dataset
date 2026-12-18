# mst-sg/MST-BRepA-v5-MechAware

## Resumen

MST-BRepA v5-MechAware es un modelo fundacional de grafos para representaciones CAD B-Rep nativas en 3D, desarrollado por Moore Solution Technology Pte. Ltd. (MST), con sede en Singapur. A diferencia de los enfoques basados en mallas, nubes de puntos o vóxeles, el modelo opera directamente sobre grafos de adyacencia de caras B-Rep de OpenCASCADE (hasta 512 caras), preservando tolerancias analíticas exactas como ejes de cilindros, roscas y superficies de sellado planas.

Con 26,02 millones de parámetros (~104 MB), el modelo está diseñado para inferencia en CPU pura, sin necesidad de GPU. Se entrenó sobre 93.386 sólidos B-Rep industriales reales, incluyendo 10.029 piezas de equipos de semiconductores en producción (cajas de gas, MFC, válvulas neumáticas de diafragma, bloques IGS SEMI F78, sujetadores y soldaduras). Su relevancia actual radica en que permite ejecutar cuatro flujos de trabajo de fabricación en servidores CPU aislados y de bajo coste, evitando clústeres GPU de alto presupuesto.

El modelo se distribuye mediante una API de inferencia en CPU y despliegues Docker empresariales, mientras que el arnés de benchmarks, scripts de verificación y macros de reconstrucción para SOLIDWORKS 2024 SP5 están disponibles como código abierto bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Graph Neural Network (encoder dual-MAE geométrico y topológico con conciencia de escala) |
| Parametros totales | 26,02 millones (~104 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera sobre grafos de hasta 512 caras B-Rep) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | mst-commercial-api (licencia propietaria, pesos servidos vía API) |
| Formato de pesos | No disponible (pesos propietarios servidos vía API y Docker; arnés de benchmarks en GitHub bajo MIT) |

## Arquitectura y entrenamiento

MST-BRepA v5-MechAware emplea un encoder dual-MAE (Masked Autoencoder) geométrico y topológico con conciencia de escala, diseñado para procesar grafos de adyacencia de caras B-Rep de OpenCASCADE con hasta 512 caras. La arquitectura es un Graph Neural Network (GNN) especializado en aprendizaje geométrico profundo, que preserva la topología exacta de la B-Rep (caras NURBS, ejes de cilindros exactos, paso de rosca, superficies de sellado planas y topología de co-aristas).

El modelo se entrenó sobre 93.386 sólidos B-Rep industriales reales, de los cuales 10.029 son piezas de equipos de semiconductores en producción (cajas de gas, MFC, válvulas neumáticas de diafragma, bloques IGS SEMI F78, sujetadores y soldaduras). La información proporcionada no detalla el número total de tokens ni la composición completa del dataset, ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable es la operación directa sobre B-Rep nativa en lugar de mallas, lo que permite reconstrucciones CAD deterministas y tolerancias de fabricación exactas.

## Capacidades

- Reconocimiento de características de mecanizado (agujeros, bolsillos, ranuras, chaflanes, redondeos, roscas) con 99,67% mIoU en 8 clases CNC.
- Segmentación few-shot de características en B-Rep: 95,75% mIoU con solo 1% de datos etiquetados en MFCAD++.
- Clasificación automática de piezas industriales en 20 clases (84,27% Top-1, 95,68% Top-3) basada únicamente en geometría 3D, ignorando nombres de archivo.
- Detección de duplicados 3D en PDM/PLM mediante huella geométrica (0,07 ms por comparación), incluyendo duplicados espejo y escalados.
- Reconstrucción de árboles de características editables de SOLIDWORKS (.bas) a partir de STEP neutros "muertos" (100% de reconstrucción limpia, 87,2% de características aprobadas).
- Verificación DFM para CNC: detección de bolsillos profundos, paredes finas, radios internos ajustados y agujeros no estándar.
- Etiquetado de puertos y planos de sellado en equipos de semiconductores (83,95% mIoU / 92,47% FaceAcc en piezas PDM reales de 512 caras).
- Integración con agentes mediante servidor MCP (13 herramientas, incluyendo inspección offline de DXF/STEP y APIs en vivo).
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Reconstrucción de STEP a árbol de características de SOLIDWORKS: el modelo recupera bocetos, extrusiones, bolsillos, agujeros y redondeos desde sólidos STEP neutros, generando macros .bas que permiten ediciones deterministas en una frase. Es adecuado porque opera sobre B-Rep nativa y produce reconstrucciones verificadas al 100% en SOLIDWORKS 2024 SP5.
- Verificación DFM para mecanizado CNC: detecta bolsillos profundos, paredes finas, radios internos ajustados y agujeros no estándar directamente sobre la geometría B-Rep antes de enviar a producción, reduciendo retrabajos y costes de mecanizado.
- Búsqueda de duplicados en PDM/PLM: con 0,07 ms por comparación en CPU pura, el modelo identifica piezas idénticas, espejo o escaladas en bóvedas de más de 10.000 piezas, independientemente del nombre de archivo, rotación o traslación, reduciendo la creación de SKU duplicados y desperdicio de compras.
- Diseño de cajas de gas para semiconductores: a partir de P&ID, el modelo identifica planos de sellado, orificios de entrada/salida y huellas SEMI F78 IGS, acelerando el diseño de equipos de fábrica.
- Clasificación automática de piezas industriales: clasifica piezas en 20 clases (84,27% Top-1) usando solo geometría 3D, útil para catalogar inventarios y automatizar la organización de bibliotecas CAD.
- Auditoría offline de carpetas STEP: el CLI local (sin llamadas de red) pre-audita duplicados en carpetas de STEP, adecuado para entornos air-gapped y cumplimiento de seguridad industrial.
- Integración en asistentes de diseño con MCP: mediante el servidor MCP (13 herramientas), Claude Desktop, Cursor o Windsurf pueden inspeccionar DXF/STEP offline y consultar las APIs en vivo del modelo, habilitando flujos agénticos de diseño y verificación.

## Benchmarks y rendimiento

| Tarea de benchmark | MST-BRepA v5-MechAware | Línea base de referencia | Notas |
|---|---:|---:|---|
| Segmentación few-shot 1% en MFCAD++ | 95,75% mIoU | 67,55% (TUM/Siemens BRepA) | +28,20 puntos en few-shot |
| Segmentación 10% en MFCAD++ | 99,87% mIoU | — | Recuperación casi al techo de características de mecanizado |
| Reconocimiento de características CNC (8 clases) | 99,67% mIoU | — | Agujeros, bolsillos, ranuras, chaflanes, redondeos, roscas |
| Puertos 3D y planos de sellado en PDM real de 512 caras | 83,95% mIoU / 92,47% FaceAcc | 75,77% (v2) → 82,05% (v4) | Etiquetado directo de orificios y caras C-Seal / W-Seal / VCR |
| Auto-ID industrial de 20 clases sin nombre de archivo | 84,27% Top-1 / 95,68% Top-3 | — | Clasificación por geometría 3D pura |
| Deduplicación por huella geométrica 3D en CPU pura | 0,07 ms / comparación | — | 37,57% de tasa de duplicados descubierta en 5.452 ejemplares PDM |
| Verificación de reconstrucción en SOLIDWORKS 2024 SP5 | 100% reconstrucción limpia / 87,2% características aprobadas | — | Verificado en NIST FTC-10 y CTC-02 |

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB (inferencia en CPU pura, sin GPU requerida).
- GPU recomendadas: no aplica; el modelo está diseñado para ejecutarse en CPU.
- Cabe en consumer GPU: no aplica (no requiere GPU).
- Opciones de despliegue: API en vivo en app.mst-us.ai, despliegues Docker empresariales air-gapped, servidor MCP (v0.3.0) para Claude Desktop, Cursor y Windsurf, CLI offline de auditoría STEP.
- Latencia y throughput estimados: 0,07 ms por comparación en deduplicación 3D; el resto de latencias no están disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / Entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MST-BRepA v5-MechAware | 26,02 M | Grafos B-Rep de hasta 512 caras | 95,75% mIoU few-shot 1% MFCAD++; 99,67% mIoU CNC 8 clases | mst-commercial-api (propietaria) | API en vivo + Docker empresarial |
| TUM/Siemens BRepA | No disponible | B-Rep | 67,55% en segmentación few-shot 1% MFCAD++ | No disponible | No disponible |
| MST-BRepA v4 | No disponible | B-Rep | 82,05% mIoU en puertos PDM 512 caras | mst-commercial-api | Versión anterior |
| MST-BRepA v2 | No disponible | B-Rep | 75,77% mIoU en puertos PDM 512 caras | mst-commercial-api | Versión anterior |

## Limitaciones y advertencias

- Los pesos del modelo son propietarios y solo se sirven mediante API en vivo o despliegues Docker empresariales; no hay descarga directa de pesos.
- La licencia mst-commercial-api restringe el uso comercial; es necesario revisar los términos del archivo LICENSE antes de cualquier despliegue en producción.
- El modelo solo soporta inglés como idioma.
- La información proporcionada no detalla sesgos conocidos ni tasas de alucinación; al ser un modelo de grafos para CAD, el riesgo de alucinación se manifiesta como clasificaciones o segmentaciones incorrectas de características geométricas.
- El límite de 512 caras B-Rep por grafo puede requerir subdivisión en piezas industriales de mayor complejidad.
- La verificación de reconstrucción en SOLIDWORKS alcanza el 87,2% de características aprobadas, por lo que un 12,8% puede requerir corrección manual.
- No se dispone de información sobre cuantización, formatos de pesos alternativos ni requisitos de memoria más allá de la inferencia en CPU.
- El modelo está orientado a CAD mecánico y de semiconductores; su rendimiento en otros dominios geométricos no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/mst-sg/MST-BRepA-v5-MechAware
- Sitio del desarrollador: https://mst-us.ai
- Aplicación de inferencia en vivo: https://app.mst-us.ai
- Demo STEP a árbol de características: https://app.mst-us.ai/step-to-feature-tree
- Demo de verificación DFM CNC: https://app.mst-us.ai/step-to-feature-tree/cnc-dfm-check
- Demo de búsqueda de duplicados PDM: https://app.mst-us.ai/pdm-duplicate-search
- Demo P&ID a caja de gas 3D: https://app.mst-us.ai/pid-to-3d
- Repositorio de benchmarks (MIT): https://github.com/mst-sg/mst-brepa-benchmark
- Servidor MCP (MIT): https://github.com/mst-sg/mst-cad-mcp
