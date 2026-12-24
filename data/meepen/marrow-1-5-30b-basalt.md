# meepen/Marrow-1.5-30B-Basalt

## Resumen

Marrow-1.5-30B-Basalt es un pack cuantizado en un unico fichero del modelo multimodal meepen/Marrow-1.5-30B, publicado por el usuario meepen. Se distribuye en formato `.basalt` con cuantizacion Q4 NVFP4 (`NVFP4_PLANES`) y un tamano de 17,98 GiB (19.307.681.699 bytes), lo que reduce de forma sustancial el peso del modelo base en BF16. El pack integra en un solo artefacto el backbone de texto, un encoder de vision y un drafter especulativo DFlash-2.

El modelo esta orientado a generacion de texto creativo, roleplay y prosa multilingue, con soporte de entrada imagen-texto. Su relevancia practica reside en que agrupa texto, vision y decodificacion especulativa en un unico fichero verificado byte a byte, simplificando el despliegue en entornos con memoria limitada. La cuantizacion emplea busqueda MSE por grupo (`fp4q_rows`) con escalas de entrada estaticas calibradas en las capas MLP y normas en BF16.

El modelo base declara 30.000 millones de parametros y una ventana deslizante de 4096 tokens. No se dispone de datos publicados sobre el numero de tokens de entrenamiento ni sobre el proceso de alineacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision) con drafter especulativo DFlash-2 |
| Parametros totales | 30B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens de ventana deslizante (`sliding_window=4096`) |
| Tipos de cuantizacion | Q4 NVFP4 (`NVFP4_PLANES`); atencion/embed/head en W4A16_NVFP4, MLP en NVFP4 con escalas de entrada estaticas calibradas, normas en BF16 |
| Idiomas soportados | en, fr, it, ja, ko, ru |
| Licencia | apache-2.0 |
| Formato de pesos | `.basalt` (fichero unico de 17,98 GiB); libreria `basalt` |

## Arquitectura y entrenamiento

El backbone de texto es un transformer de 30B parametros cuantizado desde BF16 mediante el conversor oficial de Basalt (`convert.py --verify`), con verificacion SHA-256 de los 2.931 tensores y 7 secciones del pack. La cuantizacion aplica `fp4q_rows` con busqueda MSE por grupo: las proyecciones de atencion, embedding y head usan W4A16_NVFP4, las capas MLP usan NVFP4 con escalas de entrada estaticas calibradas y las normas permanecen en BF16. Se conserva la ventana deslizante de 4096 tokens y la plantilla de chat compatible con cache de prefijo.

El pack incorpora un drafter especulativo DFlash-2 (`dflash.*`) derivado de meepen/Marrow-1.5-30B-assistant, con proyecciones W4A16_NVFP4 y normas, convoluciones y `CandidateSelector` en BF16. Este drafter se ajusto sobre 1.934 secuencias on-policy del modelo Marrow-1.5-30B, lo que segun el autor aporta un +7,4 % de aceptacion en roleplay multiturno frente al drafter estandar Muse-Glimmer-1.5-30B-assistant. El encoder de vision (`v.*`) se incluye byte a byte desde meta-models/Muse-Glimmer-1.5-30B-NVFP4.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y prosa creativa, con enfasis en roleplay y escritura narrativa.
- Entrada multimodal imagen-texto mediante el encoder de vision incluido.
- Decodificacion especulativa con el drafter DFlash-2 para acelerar la generacion.
- Soporte multilingue en ingles, frances, italiano, japones, coreano y ruso.
- Cache de prefijo compatible con la plantilla de chat incluida.
- No se indica soporte de tool calling, function calling ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Roleplay y narrativa interactiva: el modelo esta ajustado para prosa y conversaciones de personajes, y el drafter DFlash-2 mejora la aceptacion en roleplay multiturno, reduciendo la latencia percibida en sesiones largas.
- Generacion de ficcion y escritura creativa: la orientacion a `creative-writing` y `prose` lo hace adecuado para asistencia en redaccion narrativa en los seis idiomas soportados.
- Despliegue en entornos con VRAM limitada: el pack Q4 de 17,98 GiB permite ejecutar un modelo de 30B en GPUs de gama alta de consumo o profesional con menos memoria que la version BF16.
- Aplicaciones imagen-texto: el encoder de vision integrado permite tareas de descripcion de imagenes o dialogos guiados por imagen.
- Servicio multilingue de atencion al cliente con matiz creativo: la ventana deslizante de 4096 tokens admite conversaciones multi-turno de extension moderada en seis idiomas.
- Evaluacion e investigacion de decodificacion especulativa: el pack incluye el drafter y el backbone en un unico fichero verificado, lo que facilita reproducir experimentos de aceptacion especulativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a meepen/Marrow-1.5-30B para resultados completos (EQ-Bench 4, RP-Bench SFW/NSFW, ARC-Challenge), pero no incluye cifras en este repositorio.

## Requisitos de hardware

- VRAM estimada: el pack ocupa 17,98 GiB en disco; se requiere al menos esa cantidad de memoria mas overhead de activaciones y cache KV para inferencia.
- GPU recomendadas: no disponible de forma explicita; por tamano, encaja en GPUs con 24 GB o mas (por ejemplo RTX 4090, A100 40GB, H100).
- Cabe en GPU de consumo: previsiblemente en RTX 4090 (24 GB) con margen ajustado; no se confirma en la informacion disponible.
- Opciones de despliegue: libreria `basalt` (formato `.basalt`); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible; el drafter DFlash-2 esta disenado para acelerar la generacion mediante decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Marrow-1.5-30B-Basalt | 30B | 4096 (sliding window) | Q4 NVFP4 (`.basalt`) | apache-2.0 | Hugging Face |
| meepen/Marrow-1.5-30B | 30B | 4096 (sliding window) | BF16 (base) | no disponible en esta ficha | Hugging Face |
| Muse-Glimmer-1.5-30B-assistant | no disponible | no disponible | no disponible | no disponible | citado como referencia del drafter |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no se documenta; como modelo generativo de texto y roleplay, es esperable en contenidos factuales.
- Limitacion de contexto: ventana deslizante de 4096 tokens, inferior a la de modelos con contexto extendido.
- Idiomas: solo se declaran en, fr, it, ja, ko y ru; el espanol no figura entre los idiomas soportados.
- Licencia: apache-2.0, permisiva para uso comercial, pero conviene verificar las condiciones del modelo base y del encoder de vision incluido.
- El pack depende de la libreria `basalt`; no se indica soporte en ecosistemas de inferencia habituales.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion de la comunidad.
- La cuantizacion Q4 puede degradar la calidad respecto al modelo base en BF16; no se aportan metricas de la perdida de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/meepen/Marrow-1.5-30B-Basalt
- Modelo base: https://huggingface.co/meepen/Marrow-1.5-30B
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Drafter de referencia: meepen/Marrow-1.5-30B-assistant (sin URL directa en la informacion disponible)
- Encoder de vision de referencia: meta-models/Muse-Glimmer-1.5-30B-NVFP4 (sin URL directa en la informacion disponible)
