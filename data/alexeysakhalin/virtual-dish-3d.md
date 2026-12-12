# alexeysakhalin/Virtual-Dish-3D

## Resumen

Virtual Dish 3D es un simulador neuro-mecanicista en tres dimensiones de biología tumoral humana, desarrollado por Alexey Petukhov (alexeysakhalin). No es un modelo de lenguaje: es un prototipo de investigación en biología computacional de sistemas que combina redes neuronales destiladas con ecuaciones bioquímicas rígidas para simular el microentorno tumoral, el ganglio linfático drenante y una red multiorgánica de metástasis. La versión documentada es la v0.35, publicada en diciembre de 2026 bajo licencia MIT para el código y CC BY 4.0 para los pesos y shards de simulación.

El sistema acopla 18 tipos celulares interactivos (malignos, linfoides, mieloides, endoteliales y estromales), 6.467 dianas virtuales de knockout CRISPR, 25 campos químicos y de citoquinas con difusión-reacción en 3D, y un visor confocal multiphotón WebGL2 interactivo. A lo largo de las versiones v0.31 a v0.35 ha incorporado bioenergética mitocondrial en bucle cerrado, regulación de cromatina perinuclear, farmacocinética sistémica TMDD para 16 anticuerpos clínicos, selección clonal darwiniana en 3D y una red vascular multiorgánica en estadio IV.

Los pesos publicados en safetensors suman 43.399.583 parámetros en FP32 (0,7 GB de repositorio). El interés actual del proyecto reside en su enfoque híbrido: usa redes neuronales destiladas para aproximar la dinámica bioquímica que sería prohibitiva de integrar numéricamente célula a célula, y acompaña el sistema con 344 teoremas verificados formalmente en Lean 4.36.0 sin `sorry`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida neuro-mecanicista: redes neuronales destiladas acopladas a ecuaciones de difusión-reacción y bioquímica rígida |
| Parámetros totales | 43.399.583 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de secuencia de texto) |
| Tipos de cuantización | no disponible (pesos publicados en FP32) |
| Idiomas soportados | no disponible (no aplica; simulador biológico) |
| Licencia | MIT (código y pruebas formales) · CC BY 4.0 (pesos, shards y ledgers) |
| Formato de pesos | safetensors (FP32) |
| Tipos celulares simulados | 18 linajes (malignos, linfoides, mieloides, endoteliales, estromales) |
| Dianas CRISPR virtuales | 6.467 |
| Campos químicos 3D | 25 (reacción-difusión y citoquinas) |
| Coordenadas intracelulares | 9.177 por célula (Tumor-4388) |
| Pruebas formales | 344 teoremas en Lean 4.36.0, 0 `sorry` |
| Escenas 3D simuladas | 188.543 |
| Framework | PyTorch |

## Arquitectura y entrenamiento

La arquitectura es un híbrido neuro-mecanicista. Las redes neuronales destiladas aproximan la dinámica bioquímica intracelular que, integrada numéricamente con miles de ecuaciones diferenciales rígidas por célula en C/CUDA, resultaría computacionalmente prohibitiva en decenas de miles de células 3D interactivas. El componente mecanicista impone conservación de masa y evita la deriva que los modelos puramente neuronales sufren en rollouts de varios días. El sistema se organiza en capas internas que cubren desde la señalización intracelular (9.177 coordenadas por célula) hasta los campos extracelulares de difusión-reacción y la red vascular multiorgánica.

El entrenamiento y la validación se documentan en dos informes científicos de cuatro páginas A4 (v0.31 y v0.35) y en un ledger de procedencia con 233 referencias verificadas. La evolución entre versiones es acumulativa: v0.32 añade bioenergética mitocondrial y cromatina perinuclear; v0.33 incorpora el ganglio linfático drenante y farmacocinética TMDD para 16 anticuerpos; v0.34 introduce cuellos de botella de presentación antigénica exoma/HLA y selección clonal darwiniana; v0.35 añade red vascular multiorgánica con 1-5 nichos metastásicos concurrentes, deleción de células T hepática por FasL, filtrado de barrera hematoencefálica, ctDNA plasmático, 730 perfiles PK/PD de moléculas pequeñas, farmacología del tri-complejo RAS(ON) de daraxonrasib, difusión 3D de ADC bystander, anticuerpos biespecíficos, vacunación neoantigénica con mRNA y toxicidad medular de Friberg. La compatibilidad numérica hacia atrás se preserva al desactivar los módulos fisiológicos nuevos.

## Capacidades

- Simulación 3D de microentorno tumoral con 18 linajes celulares interactivos y 25 campos de citoquinas y químicos con difusión-reacción.
- Knockout CRISPR virtual sobre 6.467 dianas en linajes tumorales y del microentorno.
- Simulación de evolución clonal darwiniana en 3D con cuellos de botella de presentación antigénica somática exoma/HLA.
- Modelado de bioenergética mitocondrial en bucle cerrado y regulación de cromatina perinuclear.
- Farmacocinética sistémica TMDD para 16 anticuerpos clínicos y 730 perfiles PK/PD de moléculas pequeñas.
- Farmacología del tri-complejo RAS(ON) de daraxonrasib, difusión 3D de ADC bystander y anticuerpos biespecíficos.
- Vacunación neoantigénica con mRNA y toxicidad medular según el modelo de Friberg.
- Red vascular multiorgánica en estadio IV con 1-5 nichos metastásicos concurrentes, deleción de células T hepática por FasL, filtrado de barrera hematoencefálica y ctDNA plasmático.
- Visor confocal multiphotón 3D interactivo en WebGL2 con escenas de 188.543 simulaciones.
- Verificación formal de propiedades del sistema mediante 344 teoremas en Lean 4.36.0.
- No soporta tool calling, function calling, agentes conversacionales ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Investigación en oncología de sistemas: el simulador permite generar y contrastar hipótesis mecanísticas sobre dinámica tumoral sin experimentación animal, aprovechando los 18 linajes celulares y los 25 campos de citoquinas acoplados.
- Diseño de cribados CRISPR in silico: con 6.467 dianas de knockout virtual, un grupo de investigación puede priorizar dianas antes de ejecutar un cribado Perturb-seq real, reduciendo coste experimental.
- Farmacología traslacional: los 16 anticuerpos clínicos con TMDD y los 730 perfiles PK/PD de moléculas pequeñas permiten explorar regímenes de dosificación y comparar exposiciones en un entorno controlado.
- Estudio de resistencia y evolución clonal: la selección darwiniana 3D y los cuellos de botella de presentación antigénica HLA permiten modelar cómo emergen subclones resistentes bajo presión terapéutica.
- Inmuno-oncología del ganglio linfático drenante: el módulo tdLN de la v0.33 permite estudiar la activación y el tráfico de células T en el ganglio, útil para hipótesis sobre terapias basadas en células o vacunas.
- Modelado de metástasis multiorgánica: la red vascular de la v0.35 con barrera hematoencefálica, deleción hepática por FasL y ctDNA plasmático sirve para explorar la diseminación en estadio IV y el tropismo de órganos.
- Docencia y comunicación científica: el visor WebGL2 interactivo permite explorar escenas 3D de simulación, útil en formación de biología de sistemas y en la presentación de mecanismos tumorales.
- Benchmarking metodológico: los 344 teoremas Lean 4 y los ledgers de procedencia permiten auditar y reproducir las propiedades formales del sistema, útil para grupos que trabajan en verificación de modelos biológicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Los pesos FP32 suman 43,4 M de parámetros (aproximadamente 174 MB), pero el coste computacional real está dominado por la simulación de difusión-reacción y la integración bioquímica sobre decenas de miles de células, no por el forward de las redes.
- GPU recomendadas: no disponible. La model card menciona una guía de escalado GPU pero no especifica modelos concretos en la información proporcionada.
- Cabe en GPU de consumo: no disponible; el tamaño de pesos lo permitiría, pero el coste de la simulación 3D completa depende del número de células y escenas.
- Opciones de despliegue: PyTorch para los pesos safetensors; el visor interactivo se sirve como Space de Hugging Face con WebGL2. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de simulación neuro-mecanicista tumoral 3D con verificación formal en Lean 4 y el mismo alcance multiorgánico.

## Limitaciones y advertencias

- Es un prototipo de investigación en desarrollo activo: no es un dispositivo médico ni está validado, aprobado o destinado a diagnóstico, pronóstico o selección de tratamiento en pacientes.
- No es un modelo de lenguaje: carece de capacidades conversacionales, de tool calling, de agentes y multilingües; los tags de Hugging Face lo clasifican como `pipeline_tag: other`.
- Las predicciones del simulador son hipótesis mecanísticas, no evidencia clínica; cualquier conclusión debe contrastarse experimentalmente.
- La licencia es dual: MIT para código y pruebas formales, CC BY 4.0 para pesos, shards y ledgers. El uso comercial exige cumplir ambas y atribuir correctamente; conviene revisar los ficheros `LICENSES/LICENSE-MIT.txt` y `LICENSES/LICENSE-CC-BY-4.0.txt`.
- La verificación formal en Lean 4 cubre propiedades del sistema, no la validez biológica de los parámetros; 344 teoremas sin `sorry` no equivalen a validación empírica.
- No se documentan sesgos ni tasas de alucinación en el sentido habitual de modelos generativos; el riesgo análogo es la confianza excesiva en parámetros y calibraciones no validadas clínicamente.
- El repositorio es pequeño (0,7 GB) y con 96 descargas y 1 like en el momento de la consulta: la comunidad de validación independiente es todavía muy reducida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexeysakhalin/Virtual-Dish-3D
- Space interactivo 3D: https://huggingface.co/spaces/alexeysakhalin/Virtual-Dish-3D
- DOI de la release previa v0.30.1 en Zenodo: https://doi.org/10.5281/zenodo.24814597
- Resumen científico y de validación v0.35 (PDF): Virtual_Dish_3D_v035_Scientific_and_Validation_Summary.pdf
- Resumen científico y de validación v0.31 (PDF): Virtual_Dish_3D_v031_Scientific_and_Validation_Summary.pdf
- Procedencia y bibliografía verificada: PROVENANCE_AND_REFERENCES.md y REFERENCES.bib
- Licencia MIT: LICENSES/LICENSE-MIT.txt
- Licencia CC BY 4.0: LICENSES/LICENSE-CC-BY-4.0.txt
