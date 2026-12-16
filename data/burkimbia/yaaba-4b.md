# burkimbia/yaaba-4B

## Resumen

Yaaba-4B es un modelo de generacion de texto de 4.022 millones de parametros desarrollado por burkimbia, una iniciativa orientada a la lengua mooré (codigo ISO `mos`), hablada principalmente en Burkina Faso. Se trata de un ajuste fino (finetune) del modelo base `burkimbia/yaaba-4B-base`, construido sobre la arquitectura Qwen3, y disenado para conversacion y generacion de texto en mooré, frances e ingles.

Su relevancia radica en el enfoque en lenguas de bajos recursos: el mooré cuenta con muy pocos modelos publicos de calidad, y este modelo ofrece una ventana de contexto y una arquitectura modernas (familia Qwen3) adaptadas a un idioma con escasa representacion en los corpus de entrenamiento habituales. El modelo se distribuye bajo licencia Apache 2.0, aunque el acceso al repositorio esta restringido (gated) y requiere aceptar las condiciones en Hugging Face.

El repositorio ocupa 8,1 GB en formato safetensors, es compatible con transformers y text-generation-inference, y esta etiquetado como `endpoints_compatible`, lo que facilita su despliegue en infraestructura gestionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer decoder-only, segun tag `qwen3`) |
| Parametros totales | 4.022.468.096 (~4,02 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones derivadas no publicadas) |
| Idiomas soportados | mooré (`mos`), frances (`fr`), ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | burkimbia/yaaba-4B-base |
| Tamano del repositorio | 8,1 GB |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, una familia de transformers decoder-only con atencion completa y mecanismos de normalizacion modernos (RMSNorm, RoPE). Al tratarse de un finetune del modelo base `burkimbia/yaaba-4B-base`, se asume que el entrenamiento partio de un checkpoint preentrenado de la familia Qwen3 y se adapto posteriormente al mooré y a tareas conversacionales, aunque no se proporcionan detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

No se dispone de informacion sobre innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, modos de razonamiento extendido u otras). La etiqueta `conversational` sugiere que el ajuste fino incluyo datos de dialogo, pero no se documenta el procedimiento.

## Capacidades

- Generacion de texto en mooré, frances e ingles.
- Conversacion multi-turno (etiqueta `conversational`).
- Modelo base para tareas de generacion en lengua mooré, un idioma de bajos recursos.
- Compatibilidad con `text-generation-inference` y `endpoints_compatible`, lo que habilita su uso en infraestructura de inferencia gestionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision, audio o modo de pensamiento: no disponible.

## Casos de uso

- Traduccion y asistencia linguistica mooré-frances: el modelo puede emplearse para generar y reformular texto en mooré, apoyando tareas de traduccion o redaccion asistida en contextos administrativos y educativos de Burkina Faso, donde el frances es lengua oficial y el mooré es vehicular.
- Atencion al ciudadano en mooré: integrado en un chatbot de servicios publicos o sanitarios, el modelo puede gestionar conversaciones en mooré y frances, facilitando el acceso a informacion a poblaciones que no dominan el frances.
- Educacion y materiales didacticos: generacion de ejercicios, resumenes y explicaciones en mooré para escuelas y programas de alfabetizacion, aprovechando que el modelo cubre el idioma nativo.
- Investigacion en PLN de bajos recursos: como checkpoint de referencia para experimentos de fine-tuning, evaluacion de tecnicas de adaptacion linguistica y comparacion con modelos multilingues genericos en mooré.
- Prototipado de asistentes conversacionales: su compatibilidad con text-generation-inference y endpoints gestionados permite desplegar rapidamente un asistente conversacional para pruebas de concepto.
- Generacion de contenido divulgativo bilingue: produccion de articulos, guiones o publicaciones en mooré y frances para medios locales, con revision humana posterior dada la tendencia a la alucinacion de los modelos de 4B.
- Fine-tuning posterior en dominios especificos: al ser un modelo de 4B con licencia Apache 2.0, sirve como base para adaptaciones a dominios como agricultura, salud o justicia en el contexto burkines.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 8-9 GB para los pesos (4,02 B parametros), mas overhead de KV cache; en la practica, 12-16 GB de VRAM para contextos moderados.
- Cuantizacion a 8 bits (INT8): aproximadamente 4-5 GB de VRAM.
- Cuantizacion a 4 bits (GGUF Q4): aproximadamente 2,5-3 GB de VRAM, viable en GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090.
- GPU recomendadas: A100 40/80 GB, H100 para despliegue en produccion con alto throughput; RTX 4090 o RTX 3090 para inferencia local en BF16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion de 4-8 bits; en BF16 requiere al menos 12 GB.
- Opciones de despliegue: transformers, text-generation-inference (TGI), endpoints gestionados de Hugging Face; llama.cpp/Ollama no estan confirmados en la informacion disponible (no se publican pesos GGUF).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| burkimbia/yaaba-4B | ~4,02 B | no disponible | mos, fr, en | Apache 2.0 | gated |
| Qwen3-4B (base de la familia) | ~4 B | no disponible | multilingue (incluye en, fr) | Apache 2.0 (segun familia Qwen3) | abierto |
| Modelos multilingues genericos de ~4B (p. ej. Llama 3.2 3B) | ~3 B | no disponible | multilingue | licencia propia | abierto/gated |

La comparativa detallada con alternativas especificas no esta disponible en la informacion proporcionada. La principal diferencia de yaaba-4B frente a modelos multilingues genericos es su especializacion en mooré, un idioma practicamente ausente en los corpus de la mayoria de modelos comerciales.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al entrenarse sobre datos de una comunidad linguistica concreta, pueden aparecer sesgos culturales y de dominio que no se han documentado.
- Riesgo de alucinacion: propio de un modelo de 4B; en mooré, con menos datos de entrenamiento, el riesgo de generar contenido incorrecto o inventado es mayor. Se recomienda revision humana en usos sensibles.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el soporte de mooré puede degradarse fuera de los dominios cubiertos por el dataset de ajuste.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso al repositorio es restringido (gated) y requiere aceptar condiciones en Hugging Face.
- Caveats para produccion: el modelo tiene muy pocas descargas (2) y ningun like, lo que indica una validacion comunitaria practicamente nula; no hay benchmarks publicados que respalden su calidad. No se publican pesos cuantizados GGUF, lo que limita el despliegue en entornos sin GPU.
- Al ser un finetune de un modelo base de la familia Qwen3, hereda las limitaciones de la arquitectura y del preentrenamiento original, no documentadas en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/burkimbia/yaaba-4B
- Modelo base: https://huggingface.co/burkimbia/yaaba-4B-base
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
