# MIC-DKFZ/nnUNet_enhance-pet-1-6k-ct

## Resumen

nnU-Net: Dataset302_Enhance-PET-1_6k_CT es un modelo de segmentación semántica volumétrica para imagen médica, desarrollado por el grupo MIC-DKFZ (División de Imagen Médica Computacional del Centro Alemán de Investigación del Cáncer, Heidelberg). El modelo segmenta estudios de tomografía computarizada (CT) de cuerpo entero en 127 estructuras anatómicas, empleando como base el framework nnU-Net v2, un sistema de auto-configuración para segmentación biomédica.

El modelo se entrena sobre el conjunto ENHANCE.PET 1.6k, compuesto por 1683 estudios de PET/CT de cuerpo completo con [18F]FDG procedentes de autoPET, Leipzig, Careggi y UC Davis. La salida cubre 127 etiquetas anatómicas: las 125 del release público V2 de MOOSE más cerebro y cráneo. Es relevante porque proporciona una segmentación multi-órgano densa y estandarizada sobre CT, útil como paso previo en pipelines de análisis de imagen oncológica y de medicina nuclear.

Técnicamente es una red convolucional 3D completa (ResEnc L de nnU-Net) con 102 millones de parámetros, que opera sobre parches de 192 x 192 x 192 vóxeles a un espaciado isotrópico de 1,5 mm. El repositorio ocupa 0,2 GB y se distribuye bajo licencia CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN 3D tipo ResEnc L (encoder de nnU-Net con 6 etapas, 32-320 canales, bloques residuales 1-3-4-6-6-6) |
| Parametros totales | 102 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada volumétrica en parches de 192 x 192 x 192 vóxeles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, no lingüístico) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | pesos nnU-Net (checkpoint del framework nnunetv2); el repo ocupa 0,2 GB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura ResEnc L de nnU-Net, una red totalmente convolucional 3D con conexiones residuales, compuesta por un encoder de 6 etapas con anchos de 32 a 320 características y patrones de bloques 1-3-4-6-6-6. Se ejecuta con el entrenador `nnUNetTrainer__nnUNetPlans_torchres__3d_fullres` y planes personalizados `nnUNetPlans_torchres` (planificador `nnUNetPlanner_torchres`, batch size 16), configurados para parches de 192 x 192 x 192 a 1,5 mm isotrópicos en lugar de los valores por defecto de ResEnc L. El remuestreo de imágenes, segmentaciones y probabilidades se realiza con el remuestreo torch de nnU-Net (`resample_torch_fornnunet`), sin remuestreo separado en el eje z. La inferencia usa el modelo óptimo del dataset con fold_all y sin test-time mirroring.

El entrenamiento se realizó sobre la versión no anonimizada de los datos ENHANCE.PET (CT con la cabeza presente), compartida directamente por los mantenedores de ENHANCE.PET, no sobre el release público de Science Data Bank, cuyos CT están anonimizados. El conjunto comprende 1683 estudios de PET/CT de cuerpo completo con [18F]FDG. La model card no detalla el número de tokens, la composición exacta del dataset ni si hubo etapas de refinamiento posteriores.

## Capacidades

- Segmentación semántica 3D multi-órgano sobre CT de cuerpo entero con 127 clases anatómicas.
- Cobertura de estructuras cardiovasculares (miocardio, aurículas, ventrículos, aorta, arterias y venas ilíacas, vena cava inferior, vena porta-esplénica, arteria pulmonar).
- Cobertura musculoesquelética (músculos glúteos, iliopsoas, autóctonos, huesos de extremidades, clavículas, escápulas, costillas individuales 1-13 por lado).
- Cobertura de órganos abdominales y torácicos (hígado, riñones, bazo, páncreas, estómago, vesícula, glándulas suprarrenales, tiroides, pulmones por lóbulos, vejiga).
- Salida en la geometría del volumen de entrada, con remuestreo interno a 1,5 mm isotrópico.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente de segmentación.
- No dispone de capacidades multilingües, de visión general, audio ni modo thinking.

## Casos de uso

- Segmentación anatómica previa a análisis de PET/CT oncológico: el modelo genera máscaras de 127 estructuras sobre el CT, que pueden usarse para delimitar regiones de interés y cuantificar captación de FDG por órgano en estudios de cuerpo completo.
- Dosimetría y planificación en medicina nuclear: la segmentación de órganos de riesgo (riñones, hígado, bazo, pulmones, médula ósea en huesos) permite estimar dosis absorbida en terapias con radioligandos a partir de la CT.
- Análisis de composición corporal: la segmentación de músculos glúteos, iliopsoas y autóctonos, junto con huesos y tejido adiposo implícito, sirve para estudios de sarcopenia y caquexia en cohortes oncológicas.
- Segmentación de vasos y corazón para análisis cardiovascular: la cobertura de aorta, arterias y venas ilíacas, vena cava y cámaras cardíacas facilita la extracción de métricas vasculares y cardíacas en grandes cohortes retrospectivas.
- Preprocesado para pipelines de registro y atlas: las máscaras multi-órgano actúan como referencia para registro deformable entre estudios y para la construcción de atlas anatómicos poblacionales.
- Investigación en imagen médica y benchmarking: al estar basado en nnU-Net y publicarse con licencia CC-BY-4.0, sirve como baseline reproducible para comparar métodos de segmentación multi-órgano en CT de cuerpo entero.
- Docencia y validación de algoritmos: la salida densa de 127 etiquetas permite evaluar segmentadores propios contra una referencia estandarizada en entornos académicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 102 M de parámetros y parches de 192 x 192 x 192, la inferencia 3D requiere típicamente GPUs con al menos 8-16 GB de VRAM, aunque este dato no está confirmado por el autor.
- GPU recomendadas: no disponible; por el tamaño del modelo y del parche, se espera que funcione en GPUs de datacenter (A100, H100) y en GPUs de consumo de gama alta (RTX 3090, RTX 4090), sin confirmación oficial.
- Compatibilidad con GPU de consumo: probable pero no confirmada por el autor.
- Opciones de despliegue: el framework nnU-Net v2, mediante `nnUNetv2_hub predict enhance-pet-1-6k-ct` o la API Python `from nnunetv2.hub import load`. No se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nnUNet_enhance-pet-1-6k-ct (este) | 102 M | parches 192 x 192 x 192 a 1,5 mm | Segmentación CT cuerpo entero, 127 clases | CC-BY-4.0 | Hugging Face |
| TotalSegmentator (nnU-Net) | no disponible | parches 3D | Segmentación CT cuerpo entero, ~117 clases | Apache-2.0 / CC-BY-4.0 según versión | GitHub / Zenodo |
| MOOSE V2 (referencia de etiquetas) | no disponible | no disponible | Segmentación multi-órgano PET/CT, 125 clases | no disponible | Science Data Bank |
| nnU-Net ResEnc L por defecto | ~100 M (aprox.) | parches variables según dataset | Segmentación biomédica genérica | Apache-2.0 | GitHub |

La comparación con TotalSegmentator y MOOSE se basa en la categoría de tarea; los datos concretos de parámetros y contexto de esos modelos no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Modelo entrenado exclusivamente sobre la versión no anonimizada de ENHANCE.PET (CT con cabeza presente); su comportamiento sobre CT anonimizadas del release público de Science Data Bank no está garantizado.
- Entrada limitada a CT; no procesa PET ni otras modalidades, y no realiza fusión multimodal.
- Sin test-time mirroring, lo que puede reducir la robustez frente a variaciones de orientación respecto a configuraciones con augmentación en inferencia.
- Riesgo de errores en estructuras pequeñas o de bajo contraste (glándulas suprarrenales, tiroides, vasos ilíacos) y en pacientes con anatomía atípica o artefactos.
- No se documentan sesgos poblacionales; la composición demográfica de las cohortes de entrenamiento (autoPET, Leipzig, Careggi, UC Davis) no se detalla en la model card.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero conviene verificar las condiciones de los datos de origen (ENHANCE.PET y MOOSE) antes de desplegar en producción clínica.
- No es un dispositivo médico; no debe usarse para diagnóstico o decisión clínica sin validación regulatoria y supervisión profesional.
- No se han publicado métricas de rendimiento (Dice, HD95) en la información disponible, lo que impide evaluar su precisión de forma cuantitativa.

## Enlaces

- Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_enhance-pet-1-6k-ct
- nnU-Net (framework): https://github.com/MIC-DKFZ/nnUNet
- Documentación de nnU-Net: https://nnunet.readthedocs.io
- ENHANCE.PET: https://enhance-pet.org
- Release público de ENHANCE.PET en Science Data Bank: no disponible en la información proporcionada
- MOOSE (referencia de etiquetas): no disponible en la información proporcionada
