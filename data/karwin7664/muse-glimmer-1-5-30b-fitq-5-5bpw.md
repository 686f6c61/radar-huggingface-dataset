# karwin7664/Muse-Glimmer-1.5-30B-FITQ-5.5bpw

## Resumen

Muse-Glimmer-1.5-30B-FITQ-5.5bpw es una cuantizacion en formato FITQ 1.0 (Fewest-Instruction Trellis Quantization) del modelo base meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario karwin7664 el 20 de diciembre de 2026. Se trata de un checkpoint derivado orientado a portabilidad de hardware, con un presupuesto de VRAM objetivo de 24 GiB (referencia: NVIDIA GeForce RTX 3090, sm_86) y un tamano efectivo en disco del fichero de pesos de 21,95 GB a 5,50 bits por peso (bpw).

El paquete resuelve el problema de ejecutar un modelo multimodal de tipo image-text-to-text de la clase 30B en una sola GPU de consumo de 24 GB, sin necesidad de reconvertir el modelo para cada arquitectura: el fichero `.fitq` es determinista y hardware-neutral segun la especificacion FITQ 1.0, y funciona sobre CUDA sm_70+, sm_80+, sm_86, sm_89, sm_90, sm_100, sm_120 y Apple Metal. Ademas, el repositorio incluye un drafter especulativo DFlash-2 en GGUF (`muse_glimmer_1_5_30b_dflash2_vtq_t4.gguf`, 5 capas, B=16, 1,49 GB) para decodificacion especulativa sin perdida con los runtimes AmpereXceed-Dense (`axd`) y VoltaXceed-Dense (`vxd`).

La relevancia actual es que permite desplegar localmente un modelo conversacional multimodal de 30B con 32k de contexto en hardware consumer, heredando la licencia Apache-2.0 del modelo original. El repositorio tiene 31 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicacion reciente y poco contrastada por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la model card (modelo base multimodal image-text-to-text; arquitectura interna del transformer no detallada) |
| Parametros totales | 2.772.159.744 segun los metadatos del Hub (nota: la ficha del modelo lo denomina 30B; la cifra de metadatos no concuerda con la nomenclatura y no se aclara en la documentacion) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.000 tokens (32k, objetivo de calidad `--quality fast`) |
| Tipos de cuantizacion | FITQ 1.0, 5,50 bpw efectivos (trellis quantization), KV cache en q8; drafter incluido en VTQ_T4 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | FITQ 1.0 (`.fitq`) para el modelo principal; GGUF para el drafter especulativo |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base (numero de capas, tipo de atencion, dimensiones ocultas ni si emplea attention lineal o hibridez). Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF, DPO o similar. Lo unico verificable es que el pipeline declarado en el Hub es image-text-to-text y que el modelo acepta entrada de imagen ademas de texto.

La innovacion tecnica destacable no esta en el modelo base, sino en la capa de cuantizacion: FITQ 1.0 (Fewest-Instruction Trellis Quantization) es una especificacion abierta que produce checkpoints deterministas y hardware-neutrales. La asignacion de cuantizacion se determina unicamente por tres parametros: presupuesto de VRAM (24 GiB), longitud de contexto (32k) y tipo de dato del KV cache (q8). La conversion se realizo en EPYC2 FITQ Model Factory sobre 3x Tesla V100 (sm_70) con el fork publico `wjsghk7664/fitq-Volta`, derivado de `Morrowmake/fitq` bajo Apache-2.0 y conforme a la especificacion FITQ 1.0 bit a bit. La integridad se verifico con `fitq verify PASS` (SHA-256 parcial `bd3b05516a25fb17eee2ce6f...`).

El repositorio anade decodificacion especulativa mediante un drafter DFlash-2 de 5 capas, batch 16 y 1,49 GB en GGUF, compatible tanto con la variante original como con una variante sin censura del modelo base, y ejecutable en los runtimes `axd` y `vxd` con modo `--no-relax` para decodificacion 100% sin perdida.

## Capacidades

- Generacion de texto conversacional multi-turno en el pipeline image-text-to-text.
- Comprension de imagenes combinada con texto (entrada multimodal).
- Generacion de codigo: la model card incluye como ejemplo una peticion para escribir una busqueda binaria iterativa en Python.
- Razonamiento de un solo paso con temperatura 0,0 en el ejemplo de uso; no se documenta un modo de razonamiento extendido ni etiquetas think.
- Decodificacion especulativa sin perdida mediante el drafter DFlash-2 incluido, con aceleracion en runtimes compatibles (`axd`, `vxd`).
- Soporte de contexto largo de hasta 32.000 tokens.
- Capacidades multilingues: no disponibles / no documentadas.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades de audio: no disponibles.

## Casos de uso

- **Asistente local de programacion en una RTX 3090**: con 21,95 GB de pesos y KV q8, el modelo cabe en 24 GiB de VRAM y puede usarse como asistente de codigo en el escritorio del desarrollador sin depender de la nube; el ejemplo oficial de la model card ya demuestra generacion de funciones en Python.
- **Analisis de documentos e imagenes en local**: al ser un modelo image-text-to-text, permite extraer informacion de capturas, diagramas o imagenes junto con texto de contexto en flujos de trabajo internos donde no se pueden enviar datos a APIs externas.
- **Generacion acelerada con decodificacion especulativa**: el repositorio incluye el drafter DFlash-2 de 1,49 GB para usar con `axd` o `vxd` en modo `--no-relax`; es adecuado para reducir latencia en generacion interactiva manteniendo salida sin perdida respecto al modelo cuantizado.
- **Despliegue portable entre generaciones de GPU**: al ser un `.fitq` hardware-neutral, el mismo fichero puede moverse de una Volta (V100) a Ampere (A100, RTX 30), Ada (RTX 40), Hopper (H100) o Blackwell (RTX 50) sin reconvertir, lo que simplifica entornos con parque heterogeneo.
- **Investigacion sobre cuantizacion a baja precision**: el checkpoint a 5,50 bpw sirve como referencia reproducible para estudiar el impacto de la cuantizacion trellis en un modelo multimodal de clase 30B comparando con el modelo base sin cuantizar.
- **Prototipado de aplicaciones conversacionales multimodales**: el formato `.fitq` y la libreria `fitq` permiten levantar rapidamente una demo conversacional con contexto de 32k y entrada de imagen antes de comprometerse con una infraestructura de produccion.
- **Evaluacion de decodificadores especulativos DFlash-2**: el drafter incluido permite medir la ganancia de throughput de la decodificacion especulativa en distintos chips (sm_70 a sm_120 y Metal) con el mismo artefacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card unicamente reporta datos operativos: tamano de 21,95 GB a 5,50 bpw, contexto objetivo de 32k, VRAM objetivo de 24 GiB, verificacion de integridad `fitq verify PASS` y el comando de ejemplo con `--ctx 8192 --max-tokens 256 --temp 0.0`. No hay cifras de latencia, throughput ni evaluaciones de calidad (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- **VRAM estimada**: 24 GiB, segun el presupuesto objetivo declarado en la model card; los pesos ocupan 21,95 GB y el KV cache usa cuantizacion q8, lo que deja margen para el contexto y los buffers de ejecucion.
- **GPU de referencia**: NVIDIA GeForce RTX 3090 24GB (sm_86), que aparece explicitamente en los tags del repositorio.
- **Arquitecturas soportadas**: CUDA sm_70 (Volta, V100), sm_80 y sm_86 (Ampere, A100/RTX 30), sm_89 (Ada, RTX 40), sm_90 (Hopper, H100), sm_100 y sm_120 (Blackwell, RTX 50), asi como Apple Metal.
- **GPU recomendadas**: RTX 3090 24GB como minimo documentado; A100, H100 o RTX 4090 (24 GB en version de 24 GB) y superiores, segun la nota de portabilidad de la model card.
- **Cabe en GPU consumer**: si, en tarjetas con 24 GB o mas de VRAM; no hay datos para tarjetas de 16 GB o menos.
- **Opciones de despliegue**: runtime nativo FITQ y los runtimes `axd` (AmpereXceed-Dense) y `vxd` (VoltaXceed-Dense) para decodificacion especulativa con el drafter GGUF incluido. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | VRAM objetivo | Licencia | Notas |
|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-FITQ-5.5bpw | no claro en la ficha (metadatos Hub: 2.772.159.744; nomenclatura 30B) | 32k | FITQ 1.0 + drafter GGUF | 24 GiB | Apache-2.0 | Cuantizacion hardware-neutral, multimodal, drafter especulativo incluido |
| meta-models/Muse-Glimmer-1.5-30B | 30B (segun nombre) | no disponible | no disponible | no disponible | Apache-2.0 | Modelo base sin cuantizar; misma familia y origen |
| Variante Uncensored de Muse-Glimmer-1.5-30B | no disponible | no disponible | no disponible | no disponible | no disponible | Citada en la model card como compatible con el mismo drafter; no se aportan especificaciones |

No se dispone de informacion sobre modelos comparables de otros proveedores en el mismo rango de tamano y formato en la documentacion consultada. La comparativa con alternativas externas queda, por tanto, no disponible.

## Limitaciones y advertencias

- **Discrepancia de datos en metadatos**: el Hub declara 2.772.159.744 parametros de pesos completos, cifra incompatible con la nomenclatura "30B" del modelo y no aclarada en la model card. Conviene verificar el tamano real del modelo base antes de dimensionar infraestructura.
- **Falta de documentacion del modelo base**: no hay informacion sobre arquitectura, datos de entrenamiento, numero de idiomas ni pipeline de alineacion (RLHF/DPO), lo que impide evaluar sesgos o riesgo de alucinacion con evidencia.
- **Riesgo de alucinacion**: al no existir benchmarks publicados en la informacion disponible, el riesgo de alucinacion en tareas de codigo, matematicas o imagen no puede cuantificarse.
- **Ecosistema de ejecucion restringido**: el formato FITQ 1.0 no declara compatibilidad con vLLM, llama.cpp, Ollama o TGI; el despliegue depende de la libreria `fitq` y de los runtimes `axd`/`vxd`, mantenidos por el mismo autor del fork, con menor base de usuarios y soporte comunitario.
- **Repositorio poco contrastado**: 31 descargas y 0 likes, publicado el 20 de diciembre de 2026 y actualizado el 23 de diciembre de 2026, sin comunidad que haya replicado el resultado ni verificado la calidad de la cuantizacion.
- **Licencia**: hereda Apache-2.0 del modelo base, permisiva para uso comercial y modificacion, siempre que se conserve el fichero `LICENSE` y los avisos de atribucion; la model card advierte de que todo el peso derivado queda sujeto a los terminos del modelo original.
- **Integridad verificable pero parcial en la model card**: solo se muestran hashes SHA-256 truncados (`bd3b05516a25fb17eee2ce6f...` y `78ee8928d2217606...`); la verificacion completa requiere consultar `SHA256SUMS.txt` en el repositorio.
- **Idiomas no documentados**: no se declara que idiomas soporta el modelo, por lo que no se recomienda asumir cobertura multilingue.
- **Caveat de contexto**: el objetivo de calidad declarado es `--quality fast` a 32k; no se especifica si la calidad se degrada en longitudes cercanas al limite de contexto.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-FITQ-5.5bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Especificacion FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
- Repositorio Morrowmake/fitq: https://github.com/Morrowmake/fitq
- Fork FITQ para Volta: https://github.com/wjsghk7664/fitq-Volta
- Runtime AmpereXceed-Dense (`axd`): https://github.com/wjsghk7664/AmpereXceed-Dense
- Runtime VoltaXceed-Dense (`vxd`): https://github.com/wjsghk7664/VoltaXceed-Dense
- Hashes de integridad: `SHA256SUMS.txt` y `LICENSE` en el propio repositorio de Hugging Face
