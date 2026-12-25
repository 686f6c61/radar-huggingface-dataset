# leinops/MiniMax-H3-Uncensored-Q4_K_M

## Resumen

MiniMax-H3-Uncensored-Q4_K_M es un paquete GGUF cuantizado a Q4_K_M del modelo de difusion text-to-video con audio MiniMax-H3, publicado por el usuario leinops en Hugging Face. El bundle reune en un unico repositorio de 32,3 GB tres componentes: el transformer de difusion FL2VA podado cuantizado a Q4_K_M, un codificador de texto sin censura ("Sakura") en Q4_K_M de 14,05 GiB y los VAE de video (fp16) y audio (fp32) en safetensors. El modelo original lo desarrolla MiniMax y presenta una arquitectura de difusion transformer con generacion conjunta de video y audio a partir de prompts de texto.

Su relevancia practica reside en que permite ejecutar generacion de video con audio en hardware de consumo (una GPU de 20 GB, con el codificador de texto en CPU) mediante `stable-diffusion.cpp`, algo que el modelo base en precision original no permite. La cuantizacion Q4_K_M reduce el peso a unos 32 GB en disco y hace viable la inferencia local con tan solo 4 pasos de denoising.

Se trata de una variante sin censura y marcada como `not-for-all-audiences`, orientada a adultos y sujeta a la licencia comunitaria de MiniMax H3, que excluye expresamente a la UE, Reino Unido, Corea del Sur y Estados Unidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (FL2VA) + text encoder + VAE de video y audio |
| Parametros totales | 20.111.438.744 (metadatos Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (FL2VA y text encoder); VAE en fp16 y fp32 |
| Idiomas soportados | No disponible |
| Licencia | MiniMax H3 Community License Agreement (uso restringido por region) |
| Formato de pesos | GGUF (transformer y text encoder) y safetensors (VAE) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de difusion transformer para generacion de video (mecanismo FL2VA, segun el nombre del fichero podado) acoplado a un codificador de texto y a dos VAE, uno de video en fp16 y otro de audio en fp32, lo que indica generacion conjunta de video y audio. La variante publicada esta podada y cuantizada a Q4_K_M; no se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, pues la model card no lo detalla.

La innovacion destacable de este empaquetado es su integracion con `stable-diffusion.cpp` para inferencia local: el pipeline usa inferencia de 4 pasos con cfg-scale 1,0 y `--diffusion-fa`, con el codificador de texto descargado a CPU y el transformer de difusion en GPU. El bundle combina el transformer de leejet/MiniMax-H3-GGUF, el codificador de texto Sakura de webmp3/Sakura-MiniMax-H3-Uncensored-GGUF y los VAE de unsloth/MiniMax-H3-GGUF, sin modificar los ficheros originales.

## Capacidades

- Generacion de video a partir de texto (text-to-video) con resolucion configurable; el ejemplo usa 640x384 y 25 fotogramas.
- Generacion de audio sincronizado junto al video, mediante el VAE de audio fp32.
- Modo carente de filtros ("uncensored") gracias al text encoder Sakura.
- Ejecucion local via `stable-diffusion.cpp` con backend de codificador de texto en CPU y transformer en GPU.
- Inferencia rapida con 4 pasos de denoising y cfg-scale 1,0.
- No se documenta soporte de tool calling, agentes, vision de entrada ni otras capacidades conversacionales.

## Casos de uso

- Generacion de clips cortos de video con audio para prototipado creativo: el bundle permite crear escenas de 25 fotogramas en 640x384 con una GPU de 20 GB, adecuado para borradores rapidos mediante pocos pasos de difusion.
- Creacion de contenido artistico sin filtros: la version Sakura del text encoder elimina las moderaciones habituales, util para proyectos creativos para adultos dentro de los limites legales y de la licencia.
- Investigacion en generacion de video local: permite experimentar con modelos de difusion de video sin depender de servicios en la nube ni de hardware de datacenter.
- Benchmarking de pipelines de cuantizacion: este bundle agrupa componentes cuantizados de distintos autores y sirve para comparar la calidad de Q4_K_M frente a fp16 en generacion de video/audio.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse 100 por ciento en local con `stable-diffusion.cpp`, es apropiado cuando los prompts no deben salir de la maquina.
- Integracion en herramientas de edicion o generacion offline: el formato GGUF y el CLI `sd-cli` permiten automatizar la generacion con scripts para bancos de imagenes o pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 20 GB para el transformer de difusion en Q4_K_M; el codificador de texto (14,05 GiB) se ejecuta en CPU segun la model card.
- Tamaño en disco: aproximadamente 32,3 GB para el repositorio completo.
- GPU recomendadas: el autor indica que "necesita una GPU de 20 GB"; modelos de 24 GB como RTX 4090 o A5000 encajan, mientras que GPUs de 16 GB o menos no cubren el requisito.
- Opciones de despliegue: `stable-diffusion.cpp` mediante `sd-cli` (ejemplo oficial con `--mode vid_gen`, `--backend te=cpu` y `--diffusion-fa`); no se documentan vLLM, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-Uncensored-Q4_K_M (este) | 20,1B | No disponible | Q4_K_M | MiniMax H3 Community License (excluye UE, RU, Corea del Sur y EE. UU.) | Hugging Face |
| MiniMaxAI/MiniMax-H3 (base) | No disponible | No disponible | Original (mayor precision) | MiniMax H3 Community License | Hugging Face |
| leejet/MiniMax-H3-GGUF | No disponible | No disponible | GGUF (origen del transformer) | MiniMax H3 Community License | Hugging Face |
| Sakura-MiniMax-H3-Uncensored-GGUF (webmp3) | No disponible | No disponible | GGUF (origen del text encoder sin censura) | No disponible | Hugging Face |

No se dispone de datos de rendimiento para establecer comparativas cuantitativas con estos modelos.

## Limitaciones y advertencias

- Restriccion geografica de licencia: la MiniMax H3 Community License excluye expresamente a la Union Europea, Reino Unido, Corea del Sur y Estados Unidos, por lo que no es utilizable comercialmente en esas jurisdicciones.
- Obligacion de atribucion: los productos basados en estos pesos deben mostrar "MiniMax H3" en su interfaz.
- Contenido para adultos: el modelo esta marcado como `not-for-all-audiences` y es sin censura; prohibido representar menores o personas reales sin consentimiento.
- Riesgo de alucinacion y artefactos: los modelos de difusion de video con cuantizacion Q4_K_M pueden mostrar deterioro visual, incoherencias temporales o desincronizacion de audio; no se publican evaluaciones de calidad.
- Idioma: no se documentan los idiomas soportados por el text encoder.
- Peso y hardware: 32 GB de disco y 20 GB de VRAM minimos; no apto para equipos de consumo corrientes sin ajustes adicionales.
- Repositorio sin traccion: 0 descargas y 0 likes, creado el 25 de diciembre de 2026, por lo que no hay evidencia comunitaria de estabilidad ni mantenimiento.
- Funcionamiento en CPU: el codificador de texto se ejecuta en CPU y puede convertirse en un cuello de botella de latencia no cuantificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/leinops/MiniMax-H3-Uncensored-Q4_K_M
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Origen del transformer GGUF: https://huggingface.co/leejet/MiniMax-H3-GGUF
- Origen del text encoder sin censura: https://huggingface.co/webmp3/Sakura-MiniMax-H3-Uncensored-GGUF
- Origen de los VAE: https://huggingface.co/unsloth/MiniMax-H3-GGUF
