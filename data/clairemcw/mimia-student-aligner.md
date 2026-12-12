# clairemcw/mimia-student-aligner

## Resumen

Mimia student aligner es una familia de dos modelos CTC pequenos destilados del modelo Omnilingual ASR CTC 300M v2 de Meta, disenados especificamente para alineamiento forzado a nivel de palabra (word-level forced alignment) en audio multilingue. El autor, clairemcw, los publica como parte de la aplicacion Mimia y los distribuye en formato ONNX cuantizado a int8, con tamanos de 10,9 MB y 23,5 MB respectivamente, lo que los hace extremadamente ligeros para despliegue en entornos con recursos limitados.

El modelo resuelve el problema de obtener marcas temporales precisas de cada palabra en una transcripcion, una tarea fundamental para subtitulado, sincronizacion de texto y audio, analisis fonetico y herramientas de aprendizaje de idiomas. Al estar destilado del modelo teacher de 300M parametros sobre audio de FLEURS en 102 idiomas, hereda cobertura multilingue amplia con una huella de memoria minima.

Su relevancia actual radica en la combinacion de licencia Apache 2.0, formato ONNX listo para produccion y un tamano que permite ejecucion en CPU o en GPU de gama baja, algo poco habitual en alineadores multilingues de calidad. La model card advierte explicitamente de que las versiones antiguas `-r4.int8.onnx` cuantizaban tambien el banco de filtros mel y pierden aproximadamente el doble de cortes de frase, por lo que deben evitarse en favor de las versiones `-r4fix`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CTC (Connectionist Temporal Classification) sobre encoder tipo transformer, destilado de Omnilingual ASR CTC 300M v2 |
| Parametros totales | no disponible (dos variantes: student s6 y student s15; el teacher tiene 300M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (capa mel mantenida en float) |
| Idiomas soportados | 102 idiomas (cobertura del teacher via FLEURS) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`student-s6-r4fix.int8.onnx`, `student-s15-r4fix.int8.onnx`) |

## Arquitectura y entrenamiento

El modelo es un alineador CTC destilado (knowledge distillation) del teacher Omnilingual ASR CTC 300M v2 de Meta. La arquitectura subyacente es un encoder tipo transformer con cabeza CTC, exportado a ONNX por csukuangfj para su uso con sherpa-onnx. La entrada es una forma de onda mono a 16 kHz en bruto, normalizada internamente por el modelo, y la salida emplea el vocabulario `tokens.txt` del modelo Omnilingual v2.

El entrenamiento se realizo sobre audio de FLEURS (Google, CC BY 4.0), que cubre 102 idiomas, lo que explica la cobertura multilingue. Existen dos variantes de student: `s6` (10,9 MB) y `s15` (23,5 MB), presumiblemente con distinto numero de capas o dimension oculta. La cuantizacion int8 se aplica a los pesos excepto la capa mel, que se mantiene en float; la model card subraya que las versiones `-r4` antiguas cuantizaban tambien el banco de filtros mel y perdian aproximadamente el doble de cortes de frase, corregido en las versiones `-r4fix`. No se detallan en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset mas alla de FLEURS, ni si se aplico RLHF o DPO (no aplicable en un modelo CTC de alineamiento).

## Capacidades

- Alineamiento forzado a nivel de palabra (word-level forced alignment) sobre audio de 16 kHz mono.
- Deteccion de cortes de frase y limites de palabra mediante decodificacion CTC.
- Cobertura multilingue de 102 idiomas heredada del teacher y del corpus FLEURS.
- Entrada de forma de onda en bruto con normalizacion interna, sin necesidad de preprocesado externo.
- Ejecucion en formato ONNX, compatible con sherpa-onnx y otros runtimes ONNX.
- Dos variantes de tamano para equilibrar precision y consumo de recursos.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step: es un modelo acustico de alineamiento, no un LLM.
- No dispone de modo thinking, vision ni audio generativo.

## Casos de uso

- Subtitulado automatico: dado un audio y su transcripcion, el modelo genera marcas temporales por palabra para sincronizar subtitulos en multiples idiomas, gracias a su cobertura de 102 idiomas.
- Herramientas de aprendizaje de idiomas: permite resaltar la palabra que se esta pronunciando en tiempo real en una app de lectura guiada o karaoke, con latencia baja por su tamano reducido (10,9-23,5 MB).
- Analisis fonetico y linguistico: investigadores pueden obtener alineamientos palabra-audio para estudiar duraciones, pausas y ritmo en corpus multilingues.
- Sincronizacion de transcripciones en pipelines de ASR: se usa como post-proceso sobre la salida de un sistema ASR para anadir timestamps precisos antes de indexar o buscar en audio.
- Edicion de audio y video: alineacion de locuciones con guiones para doblaje, montaje o verificacion de sincronia en produccion audiovisual.
- Despliegue en dispositivos de borde: su tamano permite ejecutarlo en moviles, Raspberry Pi o navegador via ONNX Runtime, sin GPU dedicada, para aplicaciones de accesibilidad o dictado offline.
- Verificacion de calidad de transcripciones: detectar desajustes entre audio y texto comparando los cortes de frase predichos con los esperados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en ambos casos; los pesos ocupan 10,9 MB (s6) y 23,5 MB (s15), mas activaciones y buffer de audio.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Una RTX 4090 o una GPU integrada ejecutan el modelo sin problema.
- Cabe en GPU de consumo: si, en cualquier GPU consumer e incluso en CPU. Tambien en dispositivos de borde (movil, Raspberry Pi) y en navegador con ONNX Runtime Web.
- Opciones de despliegue: sherpa-onnx (runtime de referencia), ONNX Runtime (CPU/GPU/Web), y cualquier runtime compatible con ONNX. No se mencionan vLLM, llama.cpp ni Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano, se espera inferencia en tiempo real o mas rapida en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Mimia student aligner (s6/s15) | no disponible (10,9-23,5 MB en int8) | no disponible | 102 | Apache 2.0 | ONNX int8 | Hugging Face |
| Omnilingual ASR CTC 300M v2 (teacher) | 300M | no disponible | 102 | Apache 2.0 | ONNX (export de csukuangfj) | Hugging Face |
| Otros alineadores CTC multilingues | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

El teacher Omnilingual ASR CTC 300M v2 es la referencia directa: mayor capacidad pero mucho mayor huella (300M parametros frente a los pocos MB de los students). No se dispone de datos de otros alineadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo ni un LLM: no responde a prompts, no razona y no genera texto; solo produce alineamientos CTC.
- Las versiones antiguas `-r4.int8.onnx` cuantizan el banco de filtros mel y pierden aproximadamente el doble de cortes de frase; deben usarse exclusivamente las variantes `-r4fix`.
- La cobertura de 102 idiomas procede del teacher y de FLEURS; el rendimiento real por idioma puede variar y no se documenta en la model card.
- Riesgo de alucinacion no aplicable en el sentido de LLM, pero si de alineamientos erroneos en audio ruidoso, con acentos no vistos o con solapamiento de hablantes.
- Requiere audio mono a 16 kHz; otras frecuencias o canales deben remuestrearse y convertirse a mono antes de la inferencia.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar la atribucion a Meta (teacher), Google (FLEURS, CC BY 4.0) y al autor del export.
- No hay datos publicados de benchmarks ni de latencia, por lo que la validacion en produccion debe hacerse empiricamente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica poca validacion comunitaria.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/clairemcw/mimia-student-aligner
- Modelo teacher (Omnilingual ASR 300M CTC v2 int8): https://huggingface.co/clairemcw/omnilingual-asr-300M-ctc-v2-int8
- Omnilingual ASR (Meta): no disponible enlace directo en la informacion proporcionada
- FLEURS (Google): no disponible enlace directo en la informacion proporcionada
- sherpa-onnx: no disponible enlace directo en la informacion proporcionada
