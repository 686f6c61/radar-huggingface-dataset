# florian862-art/ERNIE-5.5-Flash-Preview-STQ-Basalt

## Resumen

ERNIE-5.5-Flash-Preview-STQ-Basalt es una cuantizacion comunitaria no oficial del modelo ERNIE-5.5-Flash-Preview de Baidu, empaquetada en el formato de fichero unico `.basalt` para el motor de inferencia Basalt. El pack ha sido creado por el usuario florian862-art y se distribuye como material experimental de prueba, no como un artefacto listo para produccion. Convierte los pesos originales en BF16 a una representacion STQ-Trellis `PAIR1` (variante `# experts v8`) con una media de 2.500 bits por peso, reduciendo el peso total a 108,1 GB (100,64 GiB), de los cuales 98,0 GiB se cargan en memoria, de modo que el modelo cabe en un equipo con 128 GB de RAM.

El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) con 42 capas MoE y 512 expertos enrutados por capa de dimensiones 2048x2048 en las proyecciones gate/up/down. La cuantizacion afecta unicamente a los expertos enrutados (79,24 GiB); el resto de secciones (pesos densos, drafter especulativo DSpark y tokenizer) se preservan bit a bit del pack base en Basalt. El modelo esta pensado para generacion de texto en ingles y chino.

La relevancia de esta ficha es doble: por un lado documenta un ejemplo real de cuantizacion extrema (2,5 bpw) de un modelo MoE de gran tamano para hardware de consumo; por otro, advierte de que el soporte de motor para estos packs `ernie55` STQ `PAIR1` solo existe en un pull request en borrador (Draft PR #2335) del repositorio jesdga95/basalt, aun no fusionado, por lo que su uso en produccion no esta garantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (42 capas MoE, 512 expertos enrutados por capa) con componentes densos HCA, MLA-DSA, Lightning Indexer y drafter especulativo DSpark |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | STQ-Trellis `PAIR1` (`# experts v8`, 2.500 bpw promedio) en expertos enrutados; Q8_0/BF16/F32 en secciones densas |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (fichero unico, 108,1 GB / 100,64 GiB) |

## Arquitectura y entrenamiento

El modelo base ERNIE-5.5-Flash-Preview es un transformer de mezcla de expertos con 42 capas MoE y 512 expertos enrutados por capa, cada uno con proyecciones gate/up/down de 2048x2048. Incorpora ademas componentes densos identificados en el pack como HCA, MLA-DSA y Lightning Indexer, junto con un drafter especulativo de tres etapas SWA-mHC denominado DSpark, que incluye cabeceras Markov y de confianza. Esta estructura de drafter sugiere decodificacion especulativa integrada para acelerar la generacion.

El proceso de cuantizacion de esta ficha no entrena ni ajusta el modelo: solo convierte los pesos de los expertos enrutados desde BF16 puro a STQ-Trellis `PAIR1` con calibracion Hessiana sobre 131K tokens. No se dispone de informacion sobre el numero de tokens de entrenamiento original, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. Tampoco se documentan innovaciones de atencion mas alla de los componentes citados.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento y conversacion multi-turno (heredadas del modelo base, sin evaluacion publicada en este pack).
- Decodificacion especulativa mediante el drafter DSpark de tres etapas.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Experimentacion con cuantizacion extrema en MoE: el pack permite estudiar el impacto de 2,5 bpw sobre un MoE de 42 capas y 512 expertos en un equipo de 128 GB de RAM, comparando la salida con el modelo base en BF16.
- Pruebas de motores de inferencia alternativos: sirve para validar el soporte de packs `ernie55` STQ `PAIR1` en Basalt (Draft PR #2335), tanto en configuracion de una GPU como en `--gpu-mode split` de dos GPU.
- Desarrollo de pipelines de evaluacion de cuantizaciones: util como caso de prueba para medir perplejidad y calidad de generacion frente al checkpoint original antes de adoptar el formato `.basalt` en produccion.
- Generacion de texto en ingles y chino en entornos de laboratorio: adecuado para prototipos de traduccion o redaccion bilingue donde el hardware disponible sea limitado y se acepte el caracter experimental del pack.
- Investigacion sobre decodificacion especulativa: el drafter DSpark preservado permite estudiar el rendimiento de la generacion especulativa en un modelo MoE cuantizado a muy baja precision.
- Formacion y docencia: ejemplo practico de como se documenta una cuantizacion comunitaria conforme a la seccion 4(b) de Apache 2.0, con digests SHA-256 por seccion y avisos de atribucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluacion final del pack esta aun pendiente.

## Requisitos de hardware

- RAM estimada: 98,0 GiB cargados; el pack completo ocupa 100,64 GiB en disco (108,1 GB) y cabe en un equipo con 128 GB de RAM.
- VRAM estimada: no disponible de forma explicita; el autor menciona soporte de una GPU y de dos GPU con `--gpu-mode split`.
- GPU recomendadas: no disponible. El autor calibra y evalua en una estacion de trabajo domestica con 2x RTX 5070 Ti de 16 GB.
- Cabe en GPU de consumo: si, segun el autor, mediante reparto entre dos RTX 5070 Ti de 16 GB (32 GB de VRAM total) en modo split; no se detalla el ajuste en una sola GPU de consumo.
- Opciones de despliegue: motor Basalt (libreria `basalt`), con soporte experimental en el Draft PR #2335 de jesdga95/basalt. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ERNIE-5.5-Flash-Preview-STQ-Basalt (este) | no disponible (42 capas MoE, 512 expertos) | no disponible | STQ-Trellis `PAIR1` 2,500 bpw | Apache 2.0 | Pack experimental, motor en PR no fusionado |
| baidu/ERNIE-5.5-Flash-Preview-BF16 | no disponible | no disponible | BF16 | Apache 2.0 | Oficial en Hugging Face |
| florian862-art/ERNIE-5.5-Flash-Preview-Basalt | no disponible | no disponible | Q8_0/BF16/F32 en densas, expertos en formato base | Apache 2.0 | Pack base en Basalt |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Caracter experimental: el autor indica explicitamente que el pack es de prueba y trabajo en curso; se planea un pack actualizado y una evaluacion final.
- Soporte de motor incompleto: el soporte de packs `ernie55` STQ `PAIR1` solo existe en el Draft PR #2335, no fusionado, por lo que la decision de merge sigue abierta.
- Perdida de calidad por cuantizacion: 2,500 bpw promedio sobre los expertos enrutados es una precision muy baja; no hay benchmarks publicados que cuantifiquen la degradacion frente a BF16.
- Riesgo de alucinacion: no evaluado en este pack; se hereda el comportamiento del modelo base, sin datos disponibles.
- Sesgos: no documentados en la informacion proporcionada.
- Idiomas limitados: solo ingles y chino; no se declara soporte de castellano.
- Licencia: Apache 2.0 con avisos de modificacion (seccion 4(b)) y atribucion a Baidu; el autor remite a la licencia oficial de Baidu para todos los terminos y restricciones de uso.
- Falta de afiliacion: el pack no esta patrocinado ni respaldado por Baidu, los mantenedores de Basalt, beamivalice/Sushi ni Turboderp/ExLlamaV3.
- Requisito de memoria elevado: 98,0 GiB cargados exigen un equipo con al menos 128 GB de RAM, lo que descarta la mayoria de estaciones de trabajo convencionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/florian862-art/ERNIE-5.5-Flash-Preview-STQ-Basalt
- Modelo base BF16: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview-BF16
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- Pack base en Basalt: https://huggingface.co/florian862-art/ERNIE-5.5-Flash-Preview-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
- Draft PR de soporte `ernie55` STQ `PAIR1`: https://github.com/jesdga95/basalt/pull/2335
- Fichero de pesos: https://huggingface.co/florian862-art/ERNIE-5.5-Flash-Preview-STQ-Basalt/blob/main/ERNIE-5.5-Flash-Preview-STQ-2.500bpw-FullLDLQ.basalt
- Suma de verificacion SHA-256: https://huggingface.co/florian862-art/ERNIE-5.5-Flash-Preview-STQ-Basalt/blob/main/ERNIE-5.5-Flash-Preview-STQ-2.500bpw-FullLDLQ.basalt.sha256
- Aviso de modificaciones: https://huggingface.co/florian862-art/ERNIE-5.5-Flash-Preview-STQ-Basalt/blob/main/NOTICE
- Licencia: https://huggingface.co/florian862-art/ERNIE-5.5-Flash-Preview-STQ-Basalt/blob/main/LICENSE
- Licencia oficial de Baidu: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview-BF16/blob/main/LICENSE
- Apoyo al autor: https://ko-fi.com/florian862art
