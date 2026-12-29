# fideus-labs/fidopt-registration

## Resumen

FidOpt registration es un repositorio de aplicaciones KonfAI que empaqueta las líneas base de registro (registration) de imágenes médicas del benchmark FidOpt, desarrollado por fideus-labs. No es un único modelo de red neuronal, sino una colección de aplicaciones (una carpeta por método) que incluye tanto métodos clásicos de registro deformable —elastix, ANTs SyN, NiftyReg, Demons, Greedy, Deeds— como métodos basados en aprendizaje como SynthMorph, uniGradICON/MultiGradICON, BrainMorph, ConvexAdam y enfoques de correspondencia de características (SIFT, ALIKED, DISK, LoFTR, RoMa, XFeat) combinados con LightGlue.

El propósito es reproducir de forma verificable las ejecuciones del benchmark FidOpt: cada app ejecuta el código de sus autores en una versión fijada, descargada en el primer uso, con los ajustes escritos en su `Prediction.yml`, o es un port KonfAI que produce los mismos resultados. Cada aplicación se validó contra la línea del benchmark antes de publicarse. Las apps de segmentación y síntesis residen en repositorios separados.

Es relevante ahora porque ofrece un punto de entrada reproducible y unificado (vía `konfai-apps`) para evaluar y ejecutar más de veinte métodos de registro de imágenes médicas sin gestionar manualmente entornos, dependencias y configuraciones dispares. El repositorio ocupa 3,7 GB e incluye pesos, código y previsualizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Colección heterogénea de apps de registro (no una única red): métodos clásicos (elastix, ANTs SyN, NiftyReg, Demons, Greedy, Deeds), redes (SynthMorph, uniGradICON/MultiGradICON, BrainMorph, ConvexAdam) y emparejadores de características (SIFT/ALIKED/DISK/LoFTR/RoMa/XFeat con LightGlue) |
| Parametros totales | no disponible (varía por app) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; las entradas son imágenes 2D/3D con rejilla fija) |
| Tipos de cuantizacion | no disponible; formato de inferencia ONNX para las apps que lo usan |
| Idiomas soportados | no disponible (no aplica a modelos de texto) |
| Licencia | per-app (propiedad del autor de cada método; el código escrito por fidopt es Apache-2.0); licencias por app en `app.json` y en fidopt.io/methods |
| Formato de pesos | ONNX; ejecución vía librería konfai; código/binaros/entornos descargados a `$KONFAI_TOOLS_CACHE` |

## Arquitectura y entrenamiento

No se trata de un modelo con un entrenamiento único. El repositorio agrupa las líneas base de registro de FidOpt como aplicaciones KonfAI. Cada app contiene su código (`model.py` y módulos adyacentes) o es un preset de un motor de registro, como `ConvexAdam_MIND`, `Elastix_BSpline` y `FireANTs_Greedy`, que corresponden a presets de itk-impact (port nativo de los autores para el primero). Algunas apps requieren herramientas de host: `BrainMorph` necesita `uv`; `NiftyReg` y `Deeds` requieren compilador de C++ con cmake y make.

Arquitectónicamente conviven enfoques muy distintos: optimización diferencial clásica (BSpline de elastix, SyN de ANTs, NiftyReg), registro denso iterativo (Demons, Deeds), registro deformable con métricas de información mutua o MIND (ConvexAdam), registro basado en aprendizaje con redes (SynthMorph, uniGradICON/MultiGradICON, BrainMorph) y pipelines de correspondencia de puntos clave y emparejamiento (SIFT/ALIKED/DISK/LOFTR/RoMa/XFeat + LightGlue). Las apps toman una imagen fija y una móvil ya alineadas (la etapa deformable se ejecuta sola; SynthMorph alinea también con su etapa afín en el campo) y escriben el campo de desplazamiento sobre la rejilla fija, en milímetros a lo largo de los ejes del mundo (ITK, LPS): `x` en la fija corresponde a `x + u(x)` en la móvil. No se proporcionan datos sobre número de tokens, composición de datasets de entrenamiento ni uso de RLHF/DPO, dado que la mayoría de métodos no son modelos de lenguaje.

## Capacidades

- Registro deformable de imágenes médicas 2D/3D y campos de desplazamiento densos sobre la rejilla fija en milímetros (convención ITK, LPS).
- Acepta máscaras opcionales cuando el método las soporta; `CorrField` requiere la máscara de la imagen fija.
- Ejecución de un único método por app mediante la CLI `konfai-apps infer <app> -i fixed -i moving -o out`.
- Conjunto amplio de métodos: clásicos (elastix BSpline, ANTs SyN, NiftyReg, Demons, Greedy, Deeds), aprendizaje (SynthMorph, uniGradICON/MultiGradICON, BrainMorph, ConvexAdam) y correspondencia de características (SIFT/ALIKED/DISK/LOFTR/RoMa/XFeat con LightGlue).
- Reproducibilidad verificada contra las líneas del benchmark FidOpt.
- No dispone de capacidades de texto, tool calling, agentes, visión natural ni multilingüismo; son herramientas de imagen.

## Casos de uso

- Registro de imágenes médicas en investigación reproducible: usar una app para obtener el campo de deformación a partir de imágenes fijas y móviles y comparar métodos bajo ajustes fijados por el benchmark FidOpt, gracias a la validación de cada app contra la línea del benchmark.
- Registro atlas-a-sujeto en neuroimagen: apps como `ANTs_SyN` o `BrainMorph` sobre resonancias T1, aplicables a cohortes de cerebro (por ejemplo, casos IXI o AFIDs mostrados en el repositorio).
- Registro torácico 4D-TC para seguimiento de movimiento respiratorio: apps como `Anatomix_ConvexAdam`, `CorrField` o `MultiGradICON` sobre conjuntos tipo ThoraxCBCT (Learn2Reg).
- Registro longitudinal de seguimiento oncológico: apps como `NiftyReg`, `Deeds` o `Elastix_BSpline` sobre estudios PSMA-PET-CT o UCSD-BMETS-Longitudinal para seguir cambios entre visitas.
- Registro multimodal (CT-TC o PET-CT): métodos con métricas adecuadas para modalidades cruzadas (ConvexAdam con MIND, Demons, elastix) para alinear imágenes de distinta modalidad del mismo paciente.
- Registro de imagen aérea/remota con emparejamiento de puntos: pipelines con `DISK_LightGlue`, `ALIKED_LightGlue` o `LoFTR` para alinear pares de imágenes (por ejemplo, drones, CRASAR-U-DROIDs, FIMD).
- Integración en pipelines de evaluación de modelos: invocar las apps desde scripts para generar campos de deformación y alimentar métricas estándar de registro, con entornos fijados y descargados a `$KONFAI_TOOLS_CACHE`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card afirma que cada app se validó contra la línea del benchmark FidOpt, pero no se incluyen cifras numéricas (Dice, TRE, negativa Jacobiana, etc.) en la información proporcionada; los resultados por app se enlazan externamente en fidopt.io/methods.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; varía por app y por modalidad/tamaño de imagen. El repositorio ocupa 3,7 GB con pesos y código; varias apps (clásicas) son CPU-first y no requieren GPU.
- GPU recomendadas: no disponibles; el dispositivo por app se documenta en fidopt.io/methods.
- Cabe en GPU de consumo: no se especifica; los métodos de emparejamiento de características y algunas redes suelen ejecutarse en GPU modestas, pero no se dan requisitos numéricos.
- Opciones de despliegue: `konfai-apps` (librería konfai). Requisitos adicionales por app: `uv` en el host para `BrainMorph`; compilador C++ con cmake y make para `NiftyReg` y `Deeds`; las apps basadas en ONNX usan el runtime de konfai. Los recursos de autores se descargan a `$KONFAI_TOOLS_CACHE` (por defecto `~/.cache/konfai/tools`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Aspecto | FidOpt registration | elastix (clásico) | ANTs SyN (clásico) | uniGradICON / MultiGradICON |
|---|---|---|---|---|
| Tipo | Colección de apps de registro | Motor de registro clásico | Herramienta clínica de registro | Redes de registro deformable |
| Parámetros | Varía por app | no aplica | no aplica | no disponible |
| Contexto de entrada | Imágenes 2D/3D; rejilla fija | Imágenes 2D/3D | Imágenes 2D/3D | Imágenes 2D/3D |
| Licencia | Per-app (con licencias de terceros) | Licencia upstream | Licencia upstream | Licencia upstream |
| Disponibilidad | Paquete unificado vía konfai-apps | Incluido como app de esta colección | Incluido como app de esta colección | Incluido como app de esta colección |

La comparativa directa de rendimiento entre métodos no está disponible en la información; el benchmark FidOpt proporciona métricas por app, pero no se incluyen en el repositorio suministrado.

## Limitaciones y advertencias

- Licencia per-app: cada app conserva el código y los pesos de sus autores bajo su propia licencia, nombrada en `app.json` y en la página del sitio; el código escrito por fidopt es Apache-2.0. Es obligatorio verificar la licencia específica de cada método antes de uso comercial.
- Dependencias de entorno en el host: `BrainMorph` requiere `uv`; `NiftyReg` y `Deeds` requieren C++ con cmake/make; el primer uso descarga código, binarios y pesos a `$KONFAI_TOOLS_CACHE`, lo que implica requisitos de red y espacio en disco.
- Formato de campos de desplazamiento restringido: siempre sobre la rejilla fija, en milímetros a lo largo de los ejes del mundo (ITK/LPS); cualquier integración debe respetar esa convención.
- Las apps de registro esperan imágenes fijas y móviles ya alineadas (salvo `SynthMorph`); no realizan una etapa afín global por defecto.
- No es un modelo de texto ni de lenguaje: no ofrece capacidades generativas lingüísticas, tool calling ni agentes; usarlo fuera de registro de imágenes carece de sentido.
- La información no incluye tiempo de ejecución, precisión ni requisitos de memoria detallados; los resultados de benchmarks deben consultarse en fidopt.io/methods.
- Riesgos habituales de registro médico: fallos en imágenes de bajo contraste, artefactos metálicos o anatomías anómalas pueden producir deformaciones no plausibles; conviene validar con métricas y revisión de campos.

## Enlaces

- Hugging Face: https://huggingface.co/fideus-labs/fidopt-registration
- Sitio FidOpt (métodos, licencias y resultados por app): https://fidopt.io/methods/
- Licencia general del proyecto: https://fidopt.io/methods/
- HPatches (dataset empleado en previsualizaciones): https://github.com/hpatches/hpatches-dataset
- IXI / TransMorph: https://github.com/junyuchen245/TransMorph_Transformer_for_Medical_Image_Registration/blob/main/IXI/TransMorph_on_IXI.md
- ThoraxCBCT (Learn2Reg 2023): https://learn2reg.grand-challenge.org/
- AFIDs (OpenNeuro ds004470): https://openneuro.org/datasets/ds004470
- CT Colonography (ACRIN 6664): https://www.cancerimagingarchive.net/collection/ct-colonography/
- CRASAR-U-DROIDs: https://huggingface.co/datasets/CRASAR/CRASAR-U-DROIDs/tree/c3f5421e1167bb7e88a765e3afa38bebd9898479
- PSMA-PET-CT-Lesions: https://www.cancerimagingarchive.net/collection/psma-pet-ct-lesions/
- RIDER Lung CT: https://www.cancerimagingarchive.net/collection/rider-lung-ct/
- NLST (Learn2Reg 2022-23): https://learn2reg.grand-challenge.org/
- Abdominal-DIR-QA: https://zenodo.org/records/14362785
- FIMD: https://data.mendeley.com/datasets/jkzsh6pcv4
- UCSD-BMETS-Longitudinal: https://www.cancerimagingarchive.net/collection/ucsd-bmets-longitudinal/
- COph100: https://doi.org/10.6084/m9.figshare.27061084
- Pediatric T1 MRI (OpenNeuro ds002424): https://openneuro.org/datasets/ds002424/versions/1.2.0
- AIND SmartSPIM (AWS Open Data): https://registry.opendata.aws/allen-nd-open-data/
