# maximeIci/QingYi-MT-2-494M

## Resumen

QingYi-MT 2 · 494M es un modelo de traduccion automatica bidireccional chino-ingles entrenado desde cero por Maxime Paul Le Besnerais (usuario maximeIci en Hugging Face). Emplea pesos ternarios (valores -1, 0 y +1) en la mayoria de sus capas lineales, lo que permite comprimir 494 millones de parametros en un archivo de pesos de 138,6 MB. El modelo esta disenado para inferencia offline en CPU, con un motor de inferencia propio en C++17 optimizado para ARM NEON.

El modelo nace de la necesidad de traduccion sin conexion en la aplicacion movil de lectura en chino Miju. La segunda generacion busca mejorar la calidad de traduccion dentro del mismo presupuesto de almacenamiento de la primera version (QingYi-MT 1, de 140M parametros). Segun la model card, el modelo final obtiene 30,66 de BLEU macro y 82,03 de COMET-22 en seis pruebas publicas (WMT, IWSLT y FLORES, con 7.915 entradas), frente a 30,56 BLEU y 85,44 COMET-22 de Mistral 5 Flash. La arquitectura es un transformer encoder-decoder con 24 capas de encoder y 8 de decoder, vocabulario compartido de 48K y tabla de embeddings en INT8 en la exportacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (24 capas encoder, 8 capas decoder) con pesos lineales ternarios |
| Parametros totales | 494 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 508 piezas de entrada; generacion de hasta 256 pasos |
| Tipos de cuantizacion | Pesos ternarios (-1, 0, +1) empaquetados (5 trits por byte); embeddings en INT8 en la exportacion |
| Idiomas soportados | Chino (zh) e ingles (en), en ambos sentidos |
| Licencia | MIT |
| Formato de pesos | Formato binario propio (requiere el runtime C++ suministrado); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder con 24 capas en el encoder y 8 en el decoder. La innovacion principal reside en el uso de pesos ternarios: cada peso lineal toma uno de tres valores (-1, 0 o +1), y cinco de estos pesos (243 combinaciones posibles) se empaquetan en un solo byte. El runtime de Android descomprime estos pesos mediante busquedas en tablas NEON y aplica productos escalares enteros. La tabla de embeddings se exporta en INT8 y el vocabulario compartido tiene 48K entradas.

El entrenamiento se realizo desde cero con corpus paralelos publicos y ejemplos sinteticos, incluyendo texto generado por Qwen, DeepSeek y Mistral. La model card menciona dos etapas: Stage 1 (exportacion base, antes de la adaptacion de dominio) y Stage 2 (adaptacion de dominio, de la que se promedian tres checkpoints para producir la variante Final, cuantizada tras el promedio). El informe tecnico detalla las fuentes de corpus, los schedules y el preprocesamiento. No se especifica en la informacion disponible el numero total de tokens de entrenamiento ni si se empleo RLHF o DPO.

## Capacidades

- Traduccion bidireccional chino-ingles (zh a en y en a zh) con un unico conjunto de pesos.
- Inferencia offline en CPU, disenada para dispositivos moviles ARM64 (aunque el runtime incluye tambien una ruta escalar).
- Decodificacion con beam search (beam 2 por defecto) o greedy (beam 1).
- Manejo de chino simplificado directamente; para chino tradicional, el benchmark reportado usa conversion con OpenCC a simplificado antes de la inferencia.
- Procesamiento de segmentos de hasta 508 piezas de entrada y generacion de hasta 256 pasos.
- No se mencionan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento en la informacion disponible.

## Casos de uso

- Traduccion de menus y carteles en movil sin conexion: el modelo cabe en 138,6 MB y funciona en CPU, por lo que puede integrarse en una aplicacion Android para traducir texto de carteles o menus en chino sin acceso a red, tal como se concibio para la app Miju.
- Traduccion de mensajes de chat en tiempo real offline: con un runtime C++ ligero y pesos ternarios, es adecuado para traducir conversaciones chino-ingles en dispositivos con recursos limitados.
- Aplicaciones de lectura bilingue: integrado en lectores de libros o articulos en chino para mostrar traducciones al ingles bajo demanda, aprovechando la ventana de 508 piezas de entrada.
- Traduccion de senalizacion y rotulos en entornos sin cobertura: util en viajes o zonas rurales donde no hay conectividad, con inferencia local en portatiles o moviles.
- Procesamiento por lotes en servidores de bajo coste: al ser un modelo de 494M con pesos ternarios, puede ejecutarse en CPU para traducir grandes volumenes de pares zh-en sin GPU.
- Investigacion en cuantizacion ternaria y runtimes personalizados: el codigo fuente del runtime C++17 y los kernels turbo permiten estudiar tecnicas de empaquetado de trits y optimizacion NEON.
- Traduccion de documentos tecnicos o administrativos en entornos aislados (air-gapped): al no requerir conexion, encaja en flujos con requisitos de privacidad donde no se puede enviar texto a APIs en la nube.

## Benchmarks y rendimiento

Resultados reportados en la model card (BLEU macro y COMET-22 macro en seis pruebas publicas WMT, IWSLT y FLORES, 7.915 entradas):

| Sistema | BLEU macro | COMET-22 |
|---|---:|---:|
| QingYi 2 Final | 30,66 | 82,03 |
| Mistral 5 Flash | 30,56 | 85,44 |
| QuickMT | 28,99 | 81,42 |

Resultados en EverydayZh-850 (700 ejemplos originales mas Trad150, peso igual para ambas direcciones):

| Sistema | BLEU | COMET-22 |
|---|---:|---:|
| QingYi 2 Final | 42,19 | 85,90 |

Resultados en IWSLT17 chino a ingles:

| Sistema | BLEU |
|---|---:|
| QingYi 2 Final | 26,71 |
| DeepSeek | 25,01 |
| Mistral | 22,51 |

En ingles a chino sobre texto cotidiano, Mistral obtuvo 54,43 BLEU frente a 43,12 de Final.

Comparativa de exportaciones del propio modelo:

| Exportacion | chrF++ macro | BLEU macro | COMET-22 x 100 macro |
|---|---:|---:|---:|
| Base | 42,21 | 33,92 | 83,08 |
| Final | 42,18 | 34,11 | 83,13 |

Mejora respecto a QingYi-MT 1: BLEU macro paso de 26,43 a 34,11 en nueve slices de evaluacion. La model card indica que las puntuaciones son automaticas y sin estudio de preferencia humana.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo previsto (inferencia en CPU); el archivo de pesos ocupa 138,6 MB por variante y el repositorio completo 0,3 GB.
- GPU recomendadas: no se especifican; el modelo esta orientado a CPU con optimizacion ARM NEON.
- Cabe en GPU consumer: si, por tamano (494M parametros), aunque no es el escenario objetivo ni se reportan datos de rendimiento en GPU.
- Opciones de despliegue: runtime C++17 propio con CMake 3.16+, wrapper de Python (`translate.py`), y kernels turbo separados para Android (requieren integracion en host). No se mencionan vLLM, llama.cpp, Ollama ni TGI; el formato de pesos propio exige el runtime suministrado.
- Latencia y throughput: no se proporcionan cifras concretas en la informacion disponible; la model card indica que la velocidad en CPU varia y que el informe tecnico incluye mediciones en dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BLEU macro (6 pruebas) | COMET-22 | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| QingYi-MT 2 Final | 494M (ternario) | 508 piezas entrada / 256 pasos | 30,66 | 82,03 | MIT | Hugging Face, runtime propio |
| Mistral 5 Flash | no disponible | no disponible | 30,56 | 85,44 | no disponible | API en la nube |
| QuickMT | no disponible | no disponible | 28,99 | 81,42 | no disponible | no disponible |
| QingYi-MT 1 | 140M | no disponible | 26,43 (nueve slices) | no disponible | MIT | Hugging Face |

## Limitaciones y advertencias

- La model card esta truncada en la seccion de limites; no se dispone de la lista completa de limitaciones declaradas por el autor.
- Las puntuaciones son automaticas (BLEU, chrF++, COMET-22) y no hay estudio de preferencia humana.
- En traduccion de ingles a chino sobre texto cotidiano, el modelo queda por detras de Mistral (43,12 frente a 54,43 BLEU).
- El chino tradicional no se maneja de forma nativa en los benchmarks: se convierte a simplificado con OpenCC antes de la inferencia, y el wrapper de ejemplo no aplica esa conversion.
- El formato de pesos es propio y requiere el runtime C++ suministrado; no es compatible con ecosistemas estandar como llama.cpp o vLLM.
- El modelo solo cubre chino e ingles; no hay soporte multilingue adicional.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible.
- La licencia MIT permite uso comercial, pero el despliegue exige compilar y mantener el runtime propio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maximeIci/QingYi-MT-2-494M
- QingYi-MT 1 (generacion anterior): https://huggingface.co/maximeIci/QingYi-MT-140M
- Dataset Trad150: https://huggingface.co/datasets/maximeIci/Trad150
- Informe tecnico: REPORT.md (en el repositorio del modelo)
- Puntuaciones por slice: PER_SLICE.md y per_slice_scores.csv (en el repositorio del modelo)
- README en chino: README_zh.md (en el repositorio del modelo)
- Licencia MIT: LICENSE (en el repositorio del modelo)
