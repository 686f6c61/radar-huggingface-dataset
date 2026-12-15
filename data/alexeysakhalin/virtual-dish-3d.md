# alexeysakhalin/Virtual-Dish-3D

## Resumen

Virtual Dish 3D (versión v0.40) es un prototipo de simulación computacional de biología de tumores sólidos y fisiología de órganos del huésped, desarrollado por Alexey Petukhov (usuario alexeysakhalin). No es un modelo de lenguaje ni una red neuronal generativa al uso: se presenta como un simulador neuro-mecanicista tridimensional de cuerpo completo, con verificación formal en Lean 4 y orientado a oncología computacional, inmunoterapia y gemelos digitales.

El repositorio combina código C99, pesos en safetensors, shards de simulación y ledgers, con un tamaño aproximado de 0,7 GB. La model card describe diez generaciones aditivas que abarcan desde campañas de simulación 3D de sistemas-oncología hasta disección espacial causal, cinoma de kinasas derivado de AlphaFold y controles multi-mes calibrados.

Su relevancia radica en que propone un marco formal (588 + 36 teoremas en Lean 4, sin `sorry`) para hipótesis mecanísticas en oncología, algo poco común en herramientas de simulación biológica. El autor lo etiqueta explícitamente como prototipo de investigación no clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Simulador neuro-mecanicista híbrido 3D (no disponible el detalle de capas o bloques) |
| Parametros totales | No disponible (el recuento de parámetros no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT para código, núcleos C99 y pruebas formales; CC BY 4.0 para pesos, shards y ledgers; CC BY-NC 4.0 para tablas derivadas de AlphaFold Kinome de Homo-Cellularis v2.1 |
| Formato de pesos | safetensors (librería declarada: safetensors; repo de 0,7 GB) |

## Arquitectura y entrenamiento

La model card describe un simulador neuro-mecanicista híbrido de cuerpo completo, con geometría isotrópica 3D, volúmenes ray-marched nativos de 32³ y secciones transversales sin pooling de 64x64 y 96x96. El sistema integra componentes mecanísticos (transporte, farmacocinética, farmacología de seguridad, alostasis, mecanobiología) con componentes neuronales, y se acompaña de tablas de kinoma derivadas de AlphaFold y de un atlas de células vivas denominado Homo-Cellularis v2.1 (135 tipos celulares, 16k pS/T).

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El autor menciona campañas de simulación de 188.543 escenas 3D abiertas y campañas previas de 169.142 escenas, así como un rung Open60 32³ con métricas w100 0.6060 y LOCO 0.6219. La verificación formal se realiza en Lean 4 con 588 + 36 teoremas y 0 `sorry`.

## Capacidades

- Simulación 3D de microambiente tumoral, evolución clonal y tejido linfoide.
- Modelado de transcriptómica espacial, perturb-seq, CRISPR y CITE-seq.
- Simulación multi-ómica con componente mitocondrial.
- Integración de farmacocinética y farmacología de seguridad a escala de cuerpo completo.
- Disección espacial causal (por ejemplo, inversión de signo 3D en el eje B2M x NK x CAR-T).
- Controles calibrados multi-mes y torneos de segunda biopsia.
- Verificación formal de propiedades en Lean 4.
- Visor interactivo 3D (el visor v0.39 estaba en preparación en el momento de la model card).
- No se documentan capacidades de generación de texto, tool calling, agentes ni multilingüismo, al no tratarse de un modelo de lenguaje.

## Casos de uso

- Investigación de hipótesis mecanísticas en oncología: el simulador permite probar perturbaciones (CRISPR, fármacos) sobre un modelo 3D de tumor y microambiente antes de diseñar experimentos húmedos, gracias a su representación isotrópica y a las campañas de escenas ya generadas.
- Diseño de inmunoterapias CAR-T: la disección espacial causal y la inversión de signo B2M x NK x CAR-T permiten explorar cómo cambia la respuesta según la localización espacial de las células, algo difícil de capturar en modelos 2D.
- Farmacología cuantitativa de sistemas: la integración de farmacocinética y farmacología de seguridad a escala de cuerpo completo permite simular exposiciones multi-mes y comparar con resúmenes de farmacovigilancia de openFDA FAERS.
- Gemelos digitales de pacientes simulados: los controles calibrados multi-mes y los torneos de segunda biopsia sirven para evaluar estrategias de reselección terapéutica en escenarios simulados.
- Benchmarking metodológico: las métricas Open60 32³ (w100 0.6060, LOCO 0.6219) y las pruebas formales en Lean 4 permiten usar el repositorio como referencia para comparar métodos de simulación biológica.
- Docencia y formación en biología de sistemas: el atlas Homo-Cellularis v2.1 (135 tipos celulares) y las escenas 3D abiertas (188.543) sirven como material didáctico para estudiar microambiente tumoral y evolución clonal.
- Auditoría de reproducibilidad: los ledgers, hashes SHA256 y bibliografías verificadas (52/52 referencias con PubMed + CrossRef + OpenAlex) permiten reproducir y auditar los resultados declarados.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Open60 32³ Rung 4, w100 | 0.6060 |
| Open60 32³ Rung 4, LOCO | 0.6219 |
| Teoremas Lean 4 | 588 + 36, 0 `sorry` |
| Escenas 3D abiertas | 188.543 |
| Referencias verificadas v0.40 | 52/52 (PubMed + CrossRef + OpenAlex) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, al no ser un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repo es de 0,7 GB, pero el autor advierte explícitamente de no inferir tamaño de pesos ni VRAM a partir del recuento de parámetros sin verificar.
- GPU recomendadas: no disponible. La model card menciona un visor volumétrico con ray-marching nativo 32³ y secciones 64x64 / 96x96, lo que sugiere requisitos gráficos moderados, pero no se especifican modelos de GPU.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible. Se menciona código C99, núcleos propios y un Space de Hugging Face (el visor v0.31 fue retirado y el v0.39 estaba en preparación).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (simuladores neuro-mecanísticos 3D de oncología con verificación formal en Lean 4). El propio autor referencia Homo-Cellularis v2.1 como atlas complementario, no como alternativa equivalente.

## Limitaciones y advertencias

- Prototipo de investigación no clínico: no es un dispositivo médico ni está validado para diagnóstico, selección de tratamiento o uso en pacientes.
- Licencias mixtas: el código es MIT, pero los pesos y shards son CC BY 4.0 y las tablas derivadas de AlphaFold Kinome de Homo-Cellularis v2.1 son CC BY-NC 4.0, lo que restringe el uso comercial de esas tablas concretas.
- Aviso de farmacovigilancia: los benchmarks de toxicidad off-tumor comparan con resúmenes de openFDA FAERS, y el propio aviso indica que los resultados de openFDA no están validados y no deben usarse para decisiones médicas.
- Datos de arquitectura y entrenamiento incompletos: no se especifican parámetros totales, tokens de entrenamiento, composición del dataset ni métodos de alineación.
- Visor interactivo no disponible en el momento de la model card: el visor v0.31 fue retirado y el v0.39 estaba en preparación.
- Sin datos de sesgo, alucinación o cobertura lingüística, al no tratarse de un modelo de lenguaje.
- El recuento de parámetros no está verificado y no debe usarse para estimar requisitos de hardware.

## Enlaces

- Hugging Face: https://huggingface.co/alexeysakhalin/Virtual-Dish-3D
- Atlas complementario Homo-Cellularis v2.1: https://huggingface.co/alexeysakhalin/Homo-Cellularis
- DOI previo (Zenodo v0.30.1): https://doi.org/10.5281/zenodo.24814597
- Resumen científico y de validación v0.40 (PDF): Virtual_Dish_3D_v040_Scientific_and_Validation_Summary.pdf (en el repositorio)
- Resumen científico y de validación v0.39 (PDF): Virtual_Dish_3D_v039_Scientific_and_Validation_Summary.pdf (en el repositorio)
- Resumen científico y de validación v0.35 (PDF): Virtual_Dish_3D_v035_Scientific_and_Validation_Summary.pdf (en el repositorio)
- Resumen de campaña v0.31 (PDF): Virtual_Dish_3D_v031_Scientific_and_Validation_Summary.pdf (en el repositorio)
- Informe técnico completo v0.39: V039_SCIENTIFIC_REPORT.md (en el repositorio)
- Avisos de licencias y atribuciones: LICENSES_AND_ATTRIBUTIONS_V040.md (en el repositorio)
- Bibliografías verificadas: REFERENCES_TRIPLE_CHECKED_V040.tsv y REFERENCES_TRIPLE_CHECKED_V039.tsv (en el repositorio)
- Proveniencia y referencias: PROVENANCE_AND_REFERENCES.md y REFERENCES.bib (en el repositorio)
- Hashes de verificación: SHA256SUMS_V040.txt y directorio receipts_v040/ (en el repositorio)
