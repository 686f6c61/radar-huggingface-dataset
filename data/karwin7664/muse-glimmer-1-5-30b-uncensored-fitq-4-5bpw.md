# karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ-4.5bpw

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-FITQ-4.5bpw es un checkpoint cuantizado en formato FITQ 1.0 (Fewest-Instruction Trellis Quantization) de 4,50 bits por peso, generado por la cuenta de Hugging Face karwin7664 a partir del modelo base OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored. El modelo es multimodal de tipo imagen-texto-a-texto (etiqueta de pipeline `image-text-to-text`) y esta pensado para ejecutarse en GPUs de consumo con 24 GiB de VRAM, tomando como referencia una RTX 3090 (compute capability `sm_86`).

El objetivo declarado es ofrecer un checkpoint de 30B "sin censura" en un presupuesto de memoria de 24 GiB, algo que el modelo base en precision completa no permite. Segun la model card, la cuantizacion se realizo en la "EPYC2 FITQ Model Factory" con verificacion de integridad, y el autor publica un ecosistema de motores de inferencia propios (CUDAXceed y sus bifurcaciones por arquitectura de GPU) para ejecutarlo.

La relevancia actual es doble: por un lado, la cuantizacion trellis a 4,5 bpw como alternativa a esquemas de 4 bits tipo GGUF Q4; por otro, un modelo de 30B con vision que cabe en una unica GPU de 24 GiB. El repositorio tiene 323 descargas y 0 "likes" en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card no detalla la arquitectura interna) |
| Parametros totales | 2.772.159.744 segun metadatos del Hub; el nombre del checkpoint indica 30B (dato contradictorio, modelos denso/no MoE no confirmado) |
| Parametros activos | No disponible |
| Longitud de contexto | 128k (contexto objetivo declarado en la model card) |
| Tipos de cuantizacion | FITQ 1.0 a 4,50 bits por peso (trellis quantization) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | `.fitq` (formato propio de la libreria `fitq`); el repro tambien usa etiquetas `gguf` |
| Tamano del repo | 20,3 GB (model card: 18,81 GB de artefacto a 4,50 bpw) |
| Version de modelo | 1.5 |
| Relacion con el base | Cuantizacion (`base_model_relation: quantized`) |
| Fecha de creacion | 2026-12-22 |
| Ultima actualizacion | 2026-12-30 |

## Arquitectura y entrenamiento

No se dispone de informacion publicada sobre la arquitectura del modelo base: la model card del checkpoint cuantizado solo describe el proceso de conversion. Los metadatos indican que el modelo es multimodal (imagen-texto-a-texto), por lo que previsiblemente incluye un codificador visual asociado a un decodificador de lenguaje, pero no se detalla ni el tipo de transformer, ni si hay componentes de mezcla de expertos, ni el mecanismo de procesamiento de imagen.

Respecto al entrenamiento, tampoco hay datos: se desconoce el numero de tokens, la composicion del corpus, si hubo RLHF, DPO o cualquier otra fase de alineamiento, o si el modelo fue afinado a partir de otro. La unica informacion tecnica verificable es el procedimiento de cuantizacion: FITQ 1.0, descrito por el autor como cuantizacion trellis denominada "Fewest-Instruction Trellis Quantization", aplicada con perfil `--quality fast`, verificada en integridad y diseñada para ser portable entre CUDA `sm_70+`, `sm_80+` y Metal. La cuantizacion de la cache KV se indica como `q8`.

El sufijo "Uncensored" del modelo base sugiere que se han eliminado o relajado los filtros de rechazo mediante tecnicas de afinado no especificadas, pero no hay documentacion que describa el metodo, los datos ni el alcance de esa modificacion.

## Capacidades

- Generacion multimodal imagen-texto: la etiqueta de pipeline (`image-text-to-text`) y el tipo `image-text-to-text` implican entrada de imagen junto con texto y salida textual.
- Conversacion multi-turno: etiqueta `conversational`, con ventana declarada de 128k tokens.
- Generacion de texto de uso general.
- Capacidades de razonamiento, codigo o matematicas: no documentadas ni verificadas.
- Soporte de tool calling / function calling: no disponible (no se menciona en la model card ni en metadatos).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el campo de idiomas del Hub esta vacio.
- Modo "pensamiento" o etiquetas think: no mencionado.
- El perfil "Uncensored" implica una politica de rechazo reducida, sin detalle sobre que tipo de contenido queda cubierto.

## Casos de uso

- Descripcion y analisis de imagenes en local: con 24 GiB de VRAM y cuantizacion de 4,5 bpw, ser posible procesar capturas de pantalla, fotografias o diagramas para generar descripciones o respuestas, en entornos donde no se quiere enviar datos a una API externa.
- Asistente conversacional de contexto largo en una estacion de trabajo: la ventana declarada de 128k permite mantener conversaciones extensas o analizar documentos largos junto a imagenes, con todo el estado en una unica GPU.
- Procesamiento por lotes de documentos escaneados: combinando OCR previo o directo con el decodificador multimodal, se puede generar resumenes o metadatos estructurados de modo desatendido en un equipo con RTX 3090.
- Prototipado de agentes con imagenes: al no estar documentado el tool calling, este caso es condicional; serviria para experimentos de flujos que mezclan vision y texto antes de pasar a un modelo con soporte nativo de herramientas.
- Evaluacion de tecnicas de cuantizacion: el checkpoint es un buen caso de prueba para comparar FITQ 4,5 bpw frente a GGUF Q4 en calidad de salida, dado que el autor publica el verificador y el conversor.
- Investigacion sobre alineamiento y censura: al tratarse de una variante "Uncensored", es material para estudiar como las tecnicas de eliminacion de rechazo se degradan con la cuantizacion.
- Despliegue en GPUs no-Ampere con los motores compatibles: la model card lista bifurcaciones para Turing, Ada, Hopper, Volta y Blackwell, lo que permite probar el modelo en tarjetas de distintos generaciones.
- Inferencia en entornos con presupuesto de 24 GiB: cualquier aplicacion donde el modelo base de 30B en bf16 no quepa, y el usuario solo disponga de una GPU de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K, MMMU ni de ningun otro conjunto, ni mediciones de perplejidad del proceso de cuantizacion frente al modelo original.

## Requisitos de hardware

- VRAM: presupuesto objetivo de 24 GiB segun la model card, con pesos de 18,81 GB a 4,50 bpw y cache KV a `q8`. El tamano completo del repositorio es de 20,3 GB.
- GPU de referencia: NVIDIA GeForce RTX 3090 (24 GB, `sm_86`).
- GPUs compatibles declaradas por el autor: la familia CUDAXceed cubre CUDA `sm_61` a `sm_121a`; las bifurcaciones miden Volta `sm_70`, Turing `sm_75`, Ampere `sm_80/86`, Ada `sm_89`, Hopper `sm_90a` y Blackwell `sm_100a/103a/120a/121a`. Existe soporte mencionado tambien para Metal.
- Cabe en GPU de consumo: si, siempre que tenga 24 GiB o una cuantizacion adicional mas agresiva; con 16 GB no esta garantizado.
- Opciones de despliegue: el motor propio CUDAXceed y sus bifurcaciones (AmpereXceed-Dense, VoltaXceed-Dense, TuringXceed-Dense, AdaXceed-Dense, HopperXceed-Dense, BlackwellXceed-Dense). El formato `.fitq` no es estandar, por lo que no se puede asumir compatibilidad con llama.cpp, vLLM, Ollama ni TGI; la etiqueta `gguf` del repo no viene acompañada de un artefacto GGUF documentado. La model card enlaza plantillas de despliegue en Vast.ai y RunPod.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Aspecto | Muse-Glimmer-1.5-30B-Uncensored-FITQ-4.5bpw | OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (base) | Cuantizaciones GGUF Q4 de modelos 30B densos (referencia generica) |
|---|---|---|---|
| Parametros | 30B segun nombre; 2.772.159.744 en metadatos del Hub | 30B | ~30B |
| Contexto | 128k declarado | No disponible en esta ficha | Variable |
| Formato | `.fitq` (propio) | Pesos originales del autor base | GGUF |
| Precisión | 4,50 bpw | No disponible | ~4 bpw |
| Licencia | Apache 2.0 | Apache 2.0 (heredada) | Depends del modelo |
| Motores compatibles | Solo CUDAXceed y sus bifurcaciones | Los del autor base | llama.cpp, Ollama, vLLM, etc. |
| Rendimiento medido | No disponible | No disponible | No disponible |
| Disponibilidad | Publico en Hugging Face, 323 descargas | Publico en Hugging Face | Amplia |

No hay datos comparativos publicados; la comparacion con cuantizaciones GGUF es estructural (formato, ecosistema), no de calidad.

## Limitaciones y advertencias

- Contradiccion en el numero de parametros: el nombre del repositorio indica 30B y los metadatos del Hub informan de 2.772.159.744 parametros. Hay que verificar el tamano real antes de aprovisionar hardware.
- Formato propietario: `.fitq` requiere el stack CUDAXceed o su conversor `fitq-Volta`. No hay evidencia de que funcione con vLLM, llama.cpp, TGI ni Ollama; la etiqueta `gguf` presente en el repositorio es confusa.
- Sin benchmarks ni evaluaciones de calidad: se desconoce la perdida de calidad frente al modelo base tras la cuantizacion a 4,5 bpw con perfil `--quality fast`.
- Sesgos y etiqueta "Uncensored": un modelo sin filtros de rechazo tiene un riesgo alto de generar contenido dañino, sesgado o ilegal, y no hay documentacion sobre el metodo de desalineamiento ni sobre sus efectos secundarios.
- Riesgo de alucinacion: sin datos de evaluacion, asumible un riesgo tipico de modelos de 30B cuantizados; mayor en vision por la falta de benchmarks multimodales.
- Idiomas: no declarados; no se puede asumir buen rendimiento en castellano.
- Licencia: Apache 2.0 heredada del modelo base; permite uso comercial, pero debe revisarse la LICENSE del repositorio para confirmar si se mantienen terminos adicionales.
- Soporte comunitario minimo: 0 likes y 323 descargas; el ecosistema de ejecucion depende de repositorios personales de un unico autor.
- Los enlaces de la model card a patrocinio, RunPod y Vast.ai son afiliados; no constituyen recomendacion tecnica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ-4.5bpw
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Motor de inferencia CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y guia de configuracion de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta en X: https://x.com/CudaXceed
- Conversor y verificador FITQ: https://github.com/wjsghk7664/fitq-Volta
- Bifurcaciones por arquitectura: https://github.com/wjsghk7664/AmpereXceed-Dense , https://github.com/wjsghk7664/VoltaXceed-Dense , https://github.com/wjsghk7664/TuringXceed-Dense , https://github.com/wjsghk7664/AdaXceed-Dense , https://github.com/wjsghk7664/HopperXceed-Dense , https://github.com/wjsghk7664/BlackwellXceed-Dense
- Plantillas de despliegue en la nube (enlaces de afiliado): https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FMuse-Glimmer-1.5-30B-Uncensored-FITQ-4.5bpw , https://runpod.io?ref=f5b5tjov , https://github.com/wjsghk7664/cudaxceed-cloud
