# fideus-labs/fidopt-registration

## Resumen

`fideus-labs/fidopt-registration` no es un modelo de lenguaje, sino un repositorio de aplicaciones de registro de imagen médica y 2D empaquetadas para KonfAI. Recoge los baselines de registro del proyecto FidOpt (elastix, ANTs, NiftyReg, deeds, Greedy, Demons, ConvexAdam, uniGradICON/multiGradICON, BrainMorph, SynthMorph, CorrField, Anatomix y emparejadores de características como RoMa, LoFTR, DISK, ALIKED, SIFT y XFeat), cada uno en su propia carpeta con su código y su configuración de referencia (`Prediction.yml`).

El problema que resuelve es la reproducibilidad de benchmarks de registro deformable: cada app ejecuta el código original de sus autores en una versión fijada (descargado en el primer uso) o un port a KonfAI que reproduce los mismos resultados, verificado contra la línea de referencia del benchmark antes de publicarse. La interfaz es homogénea: recibe imagen fija y móvil ya alineadas (solo etapa deformable), máscaras opcionales, y devuelve el campo de desplazamiento en la rejilla fija, en milímetros y ejes del mundo (ITK, LPS).

Es relevante para equipos de imagen médica que necesitan comparar métodos de registro de forma consistente, ejecutando tanto métodos clásicos en CPU (ANTs, NiftyReg, Elastix, Deeds, Greedy, Demons) como métodos aprendidos en GPU (uniGradICON, ConvexAdam, BrainMorph, SynthMorph, CorrField). El repositorio ocupa 2,0 GB y se distribuye bajo Apache-2.0, aunque cada app declara en su `app.json` la licencia del código que ejecuta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo único: colección de aplicaciones de registro (métodos clásicos basados en optimización y métodos aprendidos con redes neuronales) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (registro de imagen, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de texto) |
| Licencia | Apache-2.0 para el repositorio; cada app declara la licencia del código que ejecuta en `app.json` |
| Formato de pesos | Pesos y binarios de los autores descargados en caché (`$BASELINES_KONFAI_CACHE`, por defecto `~/.cache/baselines-konfai`); código Python en `model.py` y `baselines.py` |

## Arquitectura y entrenamiento

El repositorio agrupa métodos heterogéneos. Por un lado, métodos clásicos de registro deformable basados en optimización: ANTs SyN 2.6.5, NiftyReg (`reg_f3d`), Elastix B-spline (información mutua, energía de flexión, 4 resoluciones, rejilla de 10 mm), Deeds (`deedsBCV`), Greedy (NCC 2x2x2, 100x50x10) y Demons (fast symmetric forces de ITK/SimpleITK). Por otro, métodos aprendidos: uniGradICON y multiGradICON (50 pasos de optimización por instancia, con protocolo pulmonar de los autores si se activa `--set masks=true`), ConvexAdam con MIND de itk-impact (C++, sin etapa lineal), Anatomix_ConvexAdam (ConvexAdam sobre características de anatomix y MIND), BrainMorph (512 keypoints, modelo H, thin-plate splines), SynthMorph (redes afín y deformable conjuntas, port a KonfAI que incluye la etapa afín) y CorrField (rejilla de 1 mm, para pulmones). Además incluye emparejadores 2D de vismatch 1.4.0 (RoMa, LoFTR, DISK_LightGlue, ALIKED_LightGlue, SIFT_LightGlue, XFeat) seguidos de una homografía mediante MAGSAC de OpenCV.

No se dispone de información sobre datos de entrenamiento, número de tokens ni procesos de RLHF/DPO, ya que no se trata de un modelo de lenguaje. La innovación técnica del repositorio es de ingeniería y reproducibilidad: cada app fija la versión del código de los autores, escribe en `Prediction.yml` los ajustes exactos con los que se ejecutó en el benchmark y se valida contra la línea de referencia antes de publicarse. Las apps que comparten lógica usan `baselines.py`, copiado en cada carpeta mediante `build.py`.

## Capacidades

- Registro deformable de pares de imágenes médicas (TC, RM, PET-TC, CBCT torácico) y de imágenes 2D.
- Salida homogénea: campo de desplazamiento en la rejilla fija, en milímetros y ejes del mundo (ITK, LPS), con la convención `x` en la imagen fija corresponde a `x + u(x)` en la móvil.
- Soporte de máscaras opcionales para restringir el registro.
- Ejecución en CPU para ANTs, NiftyReg, Deeds, Greedy y Demons; en GPU (o CPU en algunos casos) para FireANTs_Greedy, CorrField, ConvexAdam_MIND, UniGradICON, MultiGradICON, Anatomix_ConvexAdam, BrainMorph, SynthMorph y los emparejadores 2D.
- Registro mono-modal y multi-modal según la app (Greedy y Demons están indicados para una sola modalidad; Elastix B-spline usa información mutua).
- Registro afín incluido en SynthMorph (el par no necesita alineación previa); el resto de apps asumen imágenes ya alineadas y ejecutan solo la etapa deformable.
- Estimación de homografía en 2D para los emparejadores de vismatch mediante MAGSAC de OpenCV.
- Instalación y ejecución mediante CLI: `pip install konfai-apps` y `konfai-apps infer fideus-labs/fidopt-registration:<App> -i fixed.nii.gz -i moving.nii.gz -o out`.

## Casos de uso

- Evaluación reproducible de baselines de registro: un equipo que prepara un benchmark puede ejecutar cualquiera de las apps con los ajustes exactos del benchmark original, evitando reimplementar configuraciones y facilitando la comparación entre métodos clásicos y aprendidos.
- Registro torácico en TC para seguimiento de nódulos pulmonares: usar `CorrField` (rejilla de 1 mm, GPU) o `ConvexAdam_MIND` sobre pares de TC de tórax, obteniendo el campo de desplazamiento en mm para propagar contornos o medidas de volumen.
- Registro cerebral en RM: `SynthMorph` incluye la etapa afín y no requiere prealineación, lo que simplifica pipelines de RM cerebral; `BrainMorph` ofrece registro basado en 512 keypoints con thin-plate splines para el mismo dominio.
- Registro multimodal PET-TC: `Elastix_BSpline` con información mutua y `Deeds` (usado en el caso de seguimiento PSMA-PET-CT del corpus fidopt) permiten alinear imágenes de distinta modalidad sin preprocesado específico de intensidades.
- Registro 2D para imágenes aéreas o de dron: los emparejadores `DISK_LightGlue`, `ALIKED_LightGlue` o `XFeat` seguidos de homografía MAGSAC permiten estimar la transformación entre pares de fotogramas en CPU o GPU.
- Integración en pipelines de investigación clínica: al devolver siempre el campo de desplazamiento en la rejilla fija y en coordenadas ITK LPS, la salida se puede encadenar directamente con herramientas de segmentación o dosimetría sin conversiones por método.
- Comparación de métodos en un mismo corpus: el repositorio incluye vistas previas (`preview.webp` y `preview_input.webp`) generadas sobre casos del corpus fidopt con licencias documentadas, útiles para validar cualitativamente la ejecución antes de lanzar experimentos completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que cada app se comprobó contra la línea de referencia del benchmark antes de publicarse, pero no incluye cifras de métricas (Dice, TRE, etc.) en el contenido proporcionado.

## Requisitos de hardware

- Tamaño del repositorio: 2,0 GB (incluye código y, presumiblemente, recursos de las apps; los pesos y binarios de los autores se descargan en el primer uso).
- VRAM estimada: no disponible de forma explícita; depende de la app. Las apps de GPU (CorrField, ConvexAdam_MIND, UniGradICON, MultiGradICON, Anatomix_ConvexAdam, BrainMorph, SynthMorph, FireANTs_Greedy y emparejadores 2D) requieren GPU; no se especifican cifras de memoria.
- GPU recomendadas: no disponible. `BrainMorph` indica GPU hasta arquitectura Ada y, en caso contrario, CPU.
- Apps que funcionan solo en CPU: `ANTs_SyN`, `NiftyReg`, `Elastix_BSpline`, `Deeds`, `Greedy`, `Demons`.
- Apps que funcionan en GPU o CPU: `FireANTs_Greedy`, `SynthMorph` y los emparejadores 2D (`RoMa`, `LoFTR`, `DISK_LightGlue`, `ALIKED_LightGlue`, `SIFT_LightGlue`, `XFeat`).
- Dependencias del sistema: `BrainMorph` necesita `uv` en el host; `NiftyReg` y `Deeds` necesitan compilador de C++ con cmake y make.
- Opciones de despliegue: paquete `konfai-apps` con CLI `konfai-apps infer`; caché configurable mediante `$BASELINES_KONFAI_CACHE` (por defecto `~/.cache/baselines-konfai`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo único y la información proporcionada no incluye comparativas con otros paquetes de registro.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni de propósito general: solo realiza registro de imagen; no genera texto, código ni razonamiento.
- La mayoría de apps asumen que las imágenes fija y móvil ya están alineadas y ejecutan únicamente la etapa deformable; solo `SynthMorph` incluye etapa afín.
- Restricciones de dominio: `CorrField` está indicado para pulmones; `BrainMorph` y `SynthMorph` para RM cerebral; `Greedy` y `Demons` para una sola modalidad; los emparejadores de vismatch son para imágenes 2D mono-modales.
- La licencia del repositorio es Apache-2.0, pero cada app ejecuta código de terceros con su propia licencia declarada en `app.json`; es necesario revisar cada una antes de uso comercial.
- Algunas apps descargan código, binarios, pesos y entornos de los autores en el primer uso, lo que implica dependencia de red y de la disponibilidad de esos recursos externos.
- Requisitos de entorno: `BrainMorph` necesita `uv`; `NiftyReg` y `Deeds` requieren cmake, make y compilador de C++.
- No se dispone de datos de precisión, tiempos de ejecución ni consumo de memoria, por lo que la planificación de producción debe basarse en pruebas propias.
- El repositorio tiene 0 likes y no se indica pipeline; la información sobre idiomas y licencia a nivel de repositorio en la ficha de Hugging Face figura como no disponible, aunque la model card declara Apache-2.0.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fideus-labs/fidopt-registration
- Proyecto FidOpt en GitHub: https://github.com/fideus-labs/fidopt
