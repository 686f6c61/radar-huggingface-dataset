# markjiang1/ChronoEmbryo-Oganesson

## Resumen

ChronoEmbryo Oganesson es un conjunto de modelos de visión por computador desarrollado por el usuario markjiang1 y publicado en Hugging Face, orientado al análisis de grabaciones time-lapse de embriones obtenidas mediante microscopía. El modelo aborda la clasificación de 16 estadios de desarrollo embrionario (desde tPB2 hasta tHB), la predicción de estadios futuros a partir de fotogramas observados y la reconstrucción de planos focales intermedios entre vistas ópticas registradas.

El paquete agrupa varias variantes con nombres de elementos químicos: Iridium y Platinum generan líneas temporales de desarrollo a partir de grabaciones completas; Neon y Xenon realizan pronóstico de estadios futuros; y Carbon reconstruye planos focales intermedios. Los adaptadores Focus permiten trabajar a partir de un único plano central medido. El repositorio ocupa 13,6 GB y se distribuye con pesos en formato PyTorch.

La relevancia del modelo reside en su aplicación a la monitorización automatizada de embriones en contextos de reproducción asistida e investigación del desarrollo, donde la anotación manual de estadios a partir de vídeos de microscopía es costosa. Los resultados reportados en el benchmark retenido de Nantes sitúan la precisión temporal de eventos en torno al 86 % y la precisión de fotograma en torno al 83 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (ensemble de modelos PyTorch de clasificación de imágenes; detalles no especificados) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (opera sobre ventanas de 16 fotogramas en los pronósticos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés; etiquetas y documentación) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (repositorio de 13,6 GB; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de las redes que componen cada variante. El modelo se organiza como un conjunto de ensembles: Iridium y Platinum cuentan con cuatro miembros cada uno y se ajustan sobre 649 grabaciones elegibles; sus adaptadores Focus suman cuatro adaptadores por variante, entrenados sobre 12.980 adquisiciones ópticas emparejadas por adaptador. Neon y Xenon operan sobre ventanas de fotogramas (16 en el caso de Xenon) para pronosticar estadios futuros. Carbon funciona como un ensemble de dos miembros que reconstruye los tres planos intermedios entre cuatro planos focales registrados.

El entrenamiento se apoya en grabaciones de microscopía time-lapse con anotaciones de transiciones de estadio. El benchmark de evaluación se realizó sobre 89 grabaciones de 73 grupos de portaobjetos del conjunto de Nantes, con intervalos de confianza bootstrap agrupados por portaobjetos. La evaluación de los adaptadores Focus empleó cinco particiones con portaobjetos retenidos, 560 grabaciones y 6.155 transiciones anotadas, con eliminación simulada de planos laterales. No se especifican en la información disponible el número de tokens de entrenamiento ni el uso de RLHF o DPO, que no resultan aplicables a este tipo de modelo.

## Capacidades

- Clasificación de 16 estadios de desarrollo embrionario (tPB2 a tHB) a partir de grabaciones de microscopía time-lapse.
- Generación de líneas temporales de desarrollo a partir de grabaciones completas (Iridium, Platinum).
- Generación de líneas temporales a partir de un único plano focal central medido mediante adaptadores Focus.
- Pronóstico de estadios futuros a partir de fotogramas observados (Neon con cuatro observaciones; Xenon con las 16).
- Reconstrucción de planos focales intermedios entre vistas ópticas registradas (Carbon), con salida de superficie de intensidad focal exportable a GLB.
- Evaluación de incertidumbre mediante probabilidades de estadio y NLL en los pronósticos.
- Inferencia en GPU y CPU (Neon reporta 4,1 ms en B200 y 78,3 ms en CPU con cuatro hilos).
- No se documentan capacidades de tool calling, agentes, multilingüismo ni modalidades distintas de la imagen de microscopía.

## Casos de uso

- Monitorización automatizada de desarrollo embrionario en laboratorios de reproducción asistida: Iridium o Platinum procesan grabaciones time-lapse completas y generan una línea temporal de estadios, reduciendo la anotación manual de vídeos de incubadora.
- Análisis con microscopios de plano único: los adaptadores Focus permiten obtener la línea temporal a partir de un solo plano central medido, útil en equipos que no capturan múltiples planos focales.
- Pronóstico temprano de hitos de desarrollo: Neon estima el estadio actual y futuro a partir de pocos fotogramas observados, lo que permite anticipar transiciones con margen para intervención o revisión.
- Control de calidad de adquisiciones: Xenon, con calibración sobre las 16 observaciones, ofrece pronósticos calibrados y puede señalar desviaciones respecto al desarrollo esperado.
- Reconstrucción de volumen focal: Carbon interpola los planos entre vistas registradas, lo que permite generar representaciones 3D y superficies de intensidad exportables a GLB para inspección visual o análisis morfológico.
- Investigación en biología del desarrollo: la clasificación sistemática de estadios sobre grandes cohorts (649 grabaciones) facilita estudios poblacionales de timing de desarrollo.
- Integración en pipelines de análisis de imagen: la inferencia rápida en CPU (78,3 ms por ventana) permite procesar lotes en servidores sin GPU dedicada.

## Benchmarks y rendimiento

| Receta / componente | Métrica | Resultado (IC 95 %) |
|---|---|---|
| Iridium | Precisión de fotograma | 82,9 % (79,9–85,6) |
| Iridium | Precisión temporal de eventos | 86,0 % (83,0–89,0) |
| Platinum | Precisión de fotograma | 83,5 % (80,4–86,3) |
| Platinum | Precisión temporal de eventos | 86,9 % (83,8–89,8) |
| Iridium Focus | Precisión temporal (referencia: repetición de plano central 84,26 %) | 85,15 % (+0,89 puntos; IC 0,45–1,32) |
| Neon | Precisión de estadio actual | 70,45 % |
| Neon | NLL medio de pronóstico futuro | 1,0794 |
| Xenon | NLL futuro con grupos retenidos (referencia calibrada: 1,3581) | 1,2704 (−0,0876; IC −0,0936 a −0,0818) |
| Xenon | NLL futuro del ensemble desplegado | 1,2390 |
| Carbon | MAE de imagen normalizada (referencia: interpolación lineal 0,01586) | 0,00968 (39,0 % menor) |
| Carbon | PSNR de imagen (referencia: 30,71 dB) | 35,51 dB |
| Carbon | MAE en transferencia congelada (referencia: 0,04100) | 0,02791 |
| Carbon | PSNR en transferencia congelada (referencia: 22,39 dB) | 25,27 dB |

Los resultados de Iridium y Platinum corresponden al benchmark retenido de Nantes (89 grabaciones, 73 grupos de portaobjetos). La evaluación de Focus cubre 560 grabaciones y 6.155 transiciones. Xenon se evaluó sobre 163.853 ventanas con calibración en mitades disjuntas.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio completo ocupa 13,6 GB, pero no se desglosa el tamaño por componente ni el consumo en inferencia.
- GPU recomendadas: la model card reporta inferencia en una NVIDIA B200 (4,1 ms por ventana en Neon). No se especifican requisitos mínimos ni otras GPU.
- GPU de consumo: no disponible. No se confirma que quepa en GPU de consumo, aunque el tamaño de los componentes individuales podría permitirlo; no hay datos.
- Despliegue: librería PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia: Neon reporta 4,1 ms en B200 y 78,3 ms en CPU con cuatro hilos, en lote de uno sobre 40 ventanas en memoria, incluyendo preprocesado y predicción.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card incluye referencias internas de comparación (interpolación lineal para Carbon, repetición de plano central para Focus, modelos ópticos calibrados para Xenon), pero no compara con otros modelos públicos de clasificación de embriones.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChronoEmbryo Oganesson | no disponible | no disponible | Ver tabla de benchmarks | no disponible | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia no está especificada, lo que impide confirmar si se permite uso comercial; debe contactarse con el autor antes de cualquier despliegue en producción.
- El modelo está entrenado y evaluado sobre datos de microscopía de embriones (benchmark de Nantes y una adquisición pública adicional); su generalización a otros microscopios, protocolos de tinción o especies no está documentada.
- La precisión de fotograma ronda el 83 %, y la de pronóstico de estadio actual en Neon es del 70,45 %, lo que implica un margen de error relevante para decisiones clínicas.
- Los resultados de Focus se obtuvieron con eliminación simulada de planos laterales, no con adquisiciones reales de plano único; el rendimiento en ese escenario real no está verificado.
- No se documentan sesgos demográficos ni de adquisición, pero la dependencia de un conjunto de datos limitado (649 grabaciones) puede introducir sesgo hacia las condiciones de captura de ese corpus.
- El modelo no es un sistema de diagnóstico médico; cualquier uso clínico requeriría validación regulatoria independiente.
- La documentación está únicamente en inglés y no se detallan limitaciones de contexto o idioma más allá de la modalidad de imagen.

## Enlaces

- Hugging Face: https://huggingface.co/markjiang1/ChronoEmbryo-Oganesson
- Tabla de benchmark: results/benchmark.csv (referenciada en la model card)
- Estimaciones de resultados: results/selected_results.json
- Procedencia de evaluación y demos: results/provenance.json
- Demo de línea temporal: demos/iridium-focus-timeline.png y demos/iridium-focus-timeline.csv
- Demo de reconstrucción 3D: carbon/demo/focal_orbit.gif, carbon/demo/focus_surface.glb, carbon/demo/focal_motion.gif, carbon/demo/focus_animation.glb
- Demo de planos focales: carbon/demo/focal_planes.png, carbon/demo/focal_sequence.gif
- Demo de pronóstico: neon/demo/forecast.png, xenon/demo/forecast.png
- Documentación de Carbon: carbon/README.md
