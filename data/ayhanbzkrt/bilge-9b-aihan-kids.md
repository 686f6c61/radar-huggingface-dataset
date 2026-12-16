# ayhanbzkrt/Bilge-9B-AIHan-Kids

## Resumen

Bilge-9B-AIHan-Kids es un adaptador PEFT/LoRA en turco, desarrollado por Ayhan Bozkurt sobre el modelo base BILGEM-AI/Bilge-9B-base de TÜBİTAK BİLGEM. Se trata de una adaptación de dominio orientada a la alfabetización en inteligencia artificial y en información para niños de 7 a 14 años, con respuestas breves, ejemplos cotidianos, recordatorios de verificación de fuentes y preguntas que fomentan el pensamiento crítico.

El modelo no es un modelo completo, sino un adaptador LoRA (entrenado con QLoRA de 4 bits en NF4) junto con la cabeza `lm_head` y los ficheros del tokenizer. El repositorio ocupa 3,7 GB y la relación con el modelo base es de tipo `adapter`. El autor documenta 427 registros de entrenamiento (384 de entrenamiento y 43 de validación) procedentes de documentos institucionales (UNESCO, UNICEF, OCDE, IFLA, MEB, KVKK, AI4K12, entre otros) y de proyectos educativos propios.

Su relevancia es principalmente metodológica: documenta de forma transparente el proceso de adaptación de un modelo turco de 9B a un dominio educativo concreto, incluyendo los problemas observados en las salidas y las limitaciones de la evaluación. El autor declara explícitamente que no hay estudio de eficacia de aprendizaje con niños ni certificación independiente de adecuación por edad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder de BILGEM-AI/Bilge-9B-base |
| Parametros totales | 9B en el modelo base (el adaptador LoRA añade un conjunto reducido de parámetros; no se detalla el número exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Entrenamiento con QLoRA 4-bit NF4; el adaptador se distribuye en safetensors (no se especifican cuantizaciones de inferencia publicadas) |
| Idiomas soportados | Turco (tr) |
| Licencia | Bilge Community License 1.0 (`bilge-community-1.0`) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA + `lm_head` + tokenizer) |

## Arquitectura y entrenamiento

El modelo es una adaptación de dominio mediante ajuste supervisado (SFT) con QLoRA de 4 bits sobre el modelo base turco Bilge-9B-base de TÜBİTAK BİLGEM. El repositorio contiene el adaptador PEFT/LoRA, la capa de salida `lm_head` guardada y los ficheros del tokenizer. La versión raíz del adaptador revisada es la V3, con commit `c51477b85630c343c73390c7df73c596164c7a25`.

El conjunto de datos final consta de 427 registros: 155 ejemplos de enseñanza derivados de 13 documentos de política, marco y guía (UNESCO, UNICEF, OCDE/UE, Comisión Europea, Consejo de Europa, IFLA, Foro Económico Mundial, MEB, KVKK, TEDMEM y el marco AI4K12); 40 ejemplos editoriales basados en 17 proyectos educativos del desarrollador, con 20 conceptos reorganizados en dos niveles de edad; y 232 registros de pregunta-respuesta depurados. Los datos se dividieron con `seed=42` en 384 de entrenamiento y 43 de validación. En una primera iteración se usó un corpus más amplio de 1.253 registros que fue depurado eliminando plantillas de tarea y restos de software.

El autor advierte de que la partición es a nivel de registro, por lo que variantes de la misma pregunta pueden aparecer en conjuntos distintos: al comparar el conjunto de test de 62 registros de la versión anterior con el corpus depurado, 20 preguntas coincidían con entrenamiento y una con validación. Por ello ese fichero no se usó como test final independiente.

## Capacidades

- Generación de texto conversacional en turco orientada a explicaciones breves de conceptos de inteligencia artificial, algoritmos, datos y aprendizaje automático.
- Explicación con ejemplos cotidianos adaptada a un público infantil de 7 a 14 años.
- Recordatorio de verificación de fuentes y de control de la información procedente de internet.
- Escenarios sobre intercambio de datos personales y distinción entre persona y software.
- Fomento del pensamiento crítico mediante preguntas de seguimiento cuando resulta apropiado.
- Borradores de diálogo para actividades escolares, bibliotecarias y de software educativo bajo supervisión adulta.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe: solo turco.

## Casos de uso

- Actividades escolares de alfabetización en IA: el modelo puede generar explicaciones breves de conceptos como algoritmo, dato o modelo de machine learning con ejemplos cotidianos, pensadas para ser revisadas por el docente antes de usarlas en clase.
- Talleres en bibliotecas: sirve para producir borradores de diálogo sobre cómo verificar la procedencia de una información en internet, un uso alineado con el marco AI4K12 y los documentos de IFLA incluidos en el corpus.
- Escenarios sobre privacidad: el modelo puede plantear situaciones sobre compartir datos personales y distinguir entre una persona y un sistema software, para trabajar con menores en sesiones guiadas.
- Investigación sobre adaptación de dominio en modelos turcos: el repositorio documenta el pipeline completo (preparación de datos, QLoRA, análisis de errores), lo que lo convierte en una referencia metodológica reproducible para estudiar SFT de bajo coste sobre modelos base de 9B.
- Desarrollo de software educativo: integrable como componente de un asistente en aplicaciones de aprendizaje de IA en turco, siempre con revisión humana y supervisión adulta.
- Evaluación de calidad de salidas en dominio educativo: los problemas observados y el análisis de solapamiento entre particiones sirven como caso de estudio para diseñar protocolos de evaluación más rigurosos en modelos para niños.
- Generación de preguntas de seguimiento: el modelo está entrenado para proponer preguntas que estimulen el razonamiento, útil en guiones de actividades interactivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que los resultados se basan en los registros de entrenamiento y en pruebas piloto limitadas del desarrollador, y que no existe un estudio de eficacia de aprendizaje con niños ni una evaluación independiente de adecuación por edad.

## Requisitos de hardware

- El adaptador en sí ocupa 3,7 GB en el repositorio, pero la inferencia requiere cargar el modelo base Bilge-9B-base completo (9B parámetros) más el adaptador.
- VRAM estimada para inferencia en FP16/BF16: aproximadamente 18-20 GB, suficiente para una RTX 4090 (24 GB) o una A100/H100 en configuraciones de una o varias GPU.
- Con cuantización de 8 bits: en torno a 10-12 GB, viable en GPUs consumer de gama alta como RTX 4080/4090.
- Con cuantización de 4 bits (GGUF o similar, si se convierte el modelo fusionado): en torno a 6-8 GB, potencialmente ejecutable en GPUs consumer de 8-12 GB. No se publican ficheros GGUF en el repositorio.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con la librería `peft` sobre el modelo base; para producción se puede fusionar el adaptador con el base y servir con vLLM, TGI o llama.cpp tras conversión a GGUF. No se documentan configuraciones de despliegue específicas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bilge-9B-AIHan-Kids (este) | 9B base + adaptador LoRA | No disponible | Turco | Bilge Community License 1.0 | Hugging Face (adaptador PEFT) |
| BILGEM-AI/Bilge-9B-base | 9B | No disponible | Turco | Bilge Community License 1.0 | Hugging Face |
| Otros modelos turcos de ~9B | No disponible | No disponible | Turco | No disponible | No disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables documentados en la información proporcionada. La comparación natural es con el propio modelo base Bilge-9B-base, del que este repositorio es una adaptación de dominio: el adaptador añade especialización educativa en turco a costa de un conjunto de entrenamiento muy pequeño (427 registros).

## Limitaciones y advertencias

- El autor declara explícitamente que no hay estudio de eficacia de aprendizaje con niños ni certificación independiente de adecuación por edad; el rango 7-14 años no es una validación de idoneidad evolutiva.
- Antes de usar con niños, se recomienda que un docente, bibliotecario u otro adulto responsable evalúe la adecuación al contexto.
- El modelo no determina por sí mismo la edad ni el nivel de desarrollo del niño; las opciones de 7-10 y 11-14 años son solo cambios en el prompt sobre los mismos pesos.
- Riesgo de alucinación: no se documentan tasas de error; el corpus de entrenamiento es pequeño (427 registros), lo que limita la cobertura y aumenta el riesgo de respuestas imprecisas fuera del dominio.
- La partición de datos es a nivel de registro y hay solapamiento documentado entre el test anterior y los conjuntos de entrenamiento/validación, por lo que las métricas internas no son una medida fiable de generalización.
- Solo soporta turco; no hay capacidades multilingües documentadas.
- Licencia Bilge Community License 1.0: las restricciones de uso comercial deben consultarse en https://bilge.gov.tr/license; no se detallan en la información disponible.
- Este repositorio no es una versión oficial de TÜBİTAK BİLGEM y el autor no afirma que la institución haya aprobado, probado o validado la adaptación.
- Los documentos institucionales usados como fuente no constituyen un conjunto de datos educativo oficial ni respuestas aprobadas por esas instituciones.
- No se documentan capacidades de tool calling, agentes, visión ni modo de razonamiento; no debe asumirse su disponibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ayhanbzkrt/Bilge-9B-AIHan-Kids
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia: https://bilge.gov.tr/license
- ORCID del autor: https://orcid.org/0009-0000-6638-8544
- Referencia QLoRA (arXiv:2305.14314): https://arxiv.org/abs/2305.14314
- Referencia LoRA (arXiv:2106.09685): https://arxiv.org/abs/2106.09685
