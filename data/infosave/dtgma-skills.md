# infosave/dtgma-skills

## Resumen

DTG-MA skills es un paquete de "skills" (adaptadores de bajo rango en tamaño, pero no LoRA) para Qwen3.5-0.8B publicado por infosave bajo licencia Apache 2.0. El metodo, denominado Dynamic Task-Guided Mask Activation (DTG-MA), entrena una compuerta escalar por fila de proyeccion o por neurona FFN sobre un modelo base congelado y cuantizado, y almacena unicamente esos factores de ganancia: 399.936 numeros para Qwen3.5-0.8B, lo que ocupa 1,7 MB frente a los 43,3 MB de un adaptador LoRA de rango 16 con 10,8 millones de parametros. La propuesta relevante es que, segun el autor, la exactitud se mantiene en el nivel de LoRA con una fraccion minima del tamano.

El modelo no es una red neuronal completa, sino un artefacto de especializacion que se fusiona, superpone o enruta sobre el modelo base mediante `cortiq`, un motor en Rust para ejecutar LLM en local. El repositorio de Hugging Face declara 0,0 GB de tamano y la libreria `cortiq`; las descargas registradas son 0 y los likes 2, por lo que se trata de un artefacto muy reciente (creado el 24 de noviembre de 2026) y con adopcion practicamente nula. La informacion publica esta centrada en el metodo y en la comparativa de tamano y exactitud frente a LoRA, no en las caracteristicas del modelo base subyacente.

DTG-MA esta asociado a una solicitud de patente estadounidense pendiente (No. 19/452.464, presentada el 19 de enero de 2026). El codigo abierto de `cortiq` cubre solo una parte del metodo, lo que anade una caveat relevante para quien quiera reproducir o industrializar el enfoque.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de compuertas escalares por fila (DTG-MA) sobre un transformer Qwen3.5-0.8B congelado y cuantizado |
| Parametros totales | 399.936 (compuertas entrenables del skill para Qwen3.5-0.8B); no disponible el desglose por tarea |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base cuantizado en formato `cmf`; el ejemplo de la model card usa `q8_2f` |
| Idiomas soportados | ingles (en), ruso (ru) y chino (zh) |
| Licencia | Apache 2.0 (metodo DTG-MA con patente en tramite) |
| Formato de pesos | `.cmf` (formato nativo de cortiq); el skill se exporta como `*.skill.cmf` |

## Arquitectura y entrenamiento

DTG-MA parte de un modelo base congelado y cuantizado cuyos pesos nunca se modifican. Para una tarea concreta se entrena una funcion sigmoide de compuerta `sigma(m)` sobre cada fila de salida de cada proyeccion (modo `--mask-scope linear`) o sobre cada neurona FFN (modo `--mask-scope ffn`). El archivo de skill almacena solo esos escalares de ganancia. Al aplicar el skill con `skill apply`, cada fila del modelo base se multiplica por su ganancia y se recodifica en el codec propio del base, de modo que el resultado tiene el tamano y la velocidad del modelo original, sin productos matriciales extra en tiempo de ejecucion. La model card describe cinco modalidades de aplicacion: fusion completa en el modelo, superposicion de varios skills sobre un mismo base, servidor con un skill por peticion mediante politicas de enrutado, mezcla y conmutacion dinamica de skills durante la generacion, y mascara dura (`hard mask`) en la que las neuronas cerradas no se almacenan ni se computan, produciendo un modelo mas pequeno y mas rapido que el base.

El entrenamiento se realiza con `cortiq skill bake` sobre tarjeta NVIDIA (variable `CMF_GPU=cuda`), con datos en formato de chat (system, user, assistant) y una perdida que solo cuenta la respuesta posterior a la etiqueta indicada en `--answer-after`. El ejemplo documentado usa el modelo base Qwen3.5-0.8B en cuantizacion `q8_2f`, con `--mask-scope linear`, `--mask-init 2.0`, `--lr-a 0.1`, `--lin-l1 0.02`, `--through-attn`, 750 pasos de la fase A, tamano de lote 8 y decodificacion especulativa activada en la comparativa? No disponible: la model card no menciona decodificacion especulativa ni RLHF o DPO. La evaluacion se comprobo con exactitud en un conjunto reservado (`--checkpoint-accuracy`). El skill incluye claves de identidad del base exacto contra el que se genero y `skill apply` rechaza bases distintos o recuantizados, evitando combinaciones silenciosas invalidas.

## Capacidades

- Generacion de texto especializada por tarea sobre Qwen3.5-0.8B mediante un skill de 1,7 MB o de 0,38 MB en tareas individuales.
- Especializacion en matematicas y ecuaciones diferenciales: la model card reporta 100 de 100 en problemas de coeficientes con el skill de 0,38 MB, frente a 0 de 100 del base con prompt simple.
- Aplicacion de skill por fusion, superposicion o enrutado por peticion en servidor (`cortiq serve`).
- Conmutacion dinamica de skill durante la generacion y mezcla automatica de los dos skills con mejor puntuacion de enrutado.
- Reduccion de tamano y latencia con mascara dura: especialista para texto tecnico en ruso de 705 MB frente a 733 MB del base y 89,7 frente a 86,0 tokens por segundo, con perplexidad un 14,7 % menor en texto reservado.
- Idiomas: ingles, ruso y chino.
- Soporte de tool calling, function calling, razonamiento multi-paso y modo de pensamiento: no disponible en la informacion proporcionada (depende del modelo base y no se documenta en el skill).

## Casos de uso

- Especializacion de bajo coste en matematicas tecnicas: se genera un skill de 0,38 MB con `skill bake` sobre registros de ecuaciones diferenciales y se sirve con `cortiq` sobre el base congelado, obteniendo exactitud total en problemas de coeficientes segun la model card sin reentrenar el modelo.
- Despliegue multiespecialista en una sola maquina: con `skill apply --overlay` se monta una estanteria de skills sobre el mismo base Qwen3.5-0.8B (cada skill de proyeccion completa ocupa unos 490 MB en el overlay), y `cortiq serve` elige el skill por peticion segun el mensaje del usuario.
- Clasificacion y enrutado de peticiones en produccion: el router de `cortiq` solo activa un skill cuando supera al base por el margen definido en la politica, de modo que las consultas fuera de dominio las responde el base, reduciendo el riesgo de especializacion forzada.
- Asistente conversacional en ruso tecnico: el ejemplo de mascara dura documenta un especialista de 705 MB con 89,7 tokens por segundo y un 14,7 % menos de perplexidad que el base, adecuado para despliegues en servidor con textos tecnicos en ruso.
- Adaptacion de modelos pequenos en entornos con VRAM limitada: dado que el skill se fusiona en el base y por tanto no anade memoria en tiempo de ejecucion, es viable ejecutar el descendiente especializado en una GPU de 12 GB como la RTX 3060 usada en los experimentos.
- Prototipado e investigacion de compresion de adaptadores: permite comparar en igualdad de datos, pasos y perdida un LoRA de 10,8 M parametros y 43,3 MB frente a un skill DTG-MA de 1,7 MB, sirviendo de banco de pruebas para metodologias de compresion de adaptaciones.

## Benchmarks y rendimiento

No hay una tabla de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos publicados son de la comparativa frente a LoRA en la tarea de ecuaciones diferenciales con Qwen3.5-0.8B:

| Metrica | Valor |
|---|---|
| Base, prompt simple | 0 de 100 problemas resueltos |
| Base, chat template y 300 tokens | 66 y 44 (dos conjuntos, tal como se cita en la model card) |
| Skill DTG-MA, 0,38 MB | 100 en problemas de coeficientes |
| LoRA r=16 (10,8 M parametros, 43,3 MB) | Exactitud en el nivel del skill segun la model card |
| Skill DTG-MA completo | 399.936 compuertas, 1,7 MB |
| LoRA r=16 | 43,3 MB |

## Requisitos de hardware

- El skill no anade VRAM en inferencia si se fusiona en el modelo base; el consumo lo determina Qwen3.5-0.8B en su cuantizacion (base de 733 MB en el ejemplo con `q8_2f`).
- En modalidad overlay, cada skill de proyeccion completa ocupa unos 490 MB adicionales junto al base de 796 MB en el ejemplo documentado.
- GPU recomendadas: el entrenamiento del skill (`cortiq skill bake`) requiere NVIDIA con `CMF_GPU=cuda`; los experimentos se realizaron en una RTX 3060 de 12 GB. La ejecucion de skills fusionados o superpuestos funciona en cualquier backend de cortiq, aunque no se detallan los backends soportados.
- Cabe holgadamente en GPU de consumo: la comparativa LoRA frente a DTG-MA se ejecuto integra en una RTX 3060 de 12 GB, y el modelo base de 0,8B ocupa menos de 1 GB en `q8_2f`.
- Despliegue: `cortiq` (binario de Rust via `cargo install cortiq-cli --locked --features cuda`), con modos `run`, `serve`, `skill apply` y `skill list`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 89,7 frente a 86,0 tokens por segundo para el especialista con mascara dura frente al base en el ejemplo en ruso tecnico.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DTG-MA skills (infosave) | 399.936 compuertas, 1,7 MB | No disponible | Nivel LoRA en la tarea evaluada; 100 de 100 en coeficientes | Apache 2.0, con patente pendiente | Hugging Face, 0 descargas, 2 likes |
| LoRA r=16 sobre Qwen3.5-0.8B | 10,8 M parametros, 43,3 MB | El del base | Nivel comparable al skill segun el autor | Apache 2.0 | Formatos estandar (safetensors) |
| Qwen3.5-0.8B sin adaptar | 0,8 B, 733 MB en `q8_2f` | No disponible | 0 de 100 en prompt simple; 66 y 44 con chat template | No disponible en este contexto | Ampliamente disponible |

## Limitaciones y advertencias

- Sesgos concretos del base Qwen3.5-0.8B no documentados; el skill hereda cualquier sesgo del modelo subyacente.
- Riesgo de alucinacion no evaluado en la model card; la tarea de referencia (ecuaciones diferenciales) tiene respuesta verificable, lo que no extrapola a tareas abiertas.
- El skill esta atado al base exacto contra el que se genero: `skill apply` rechaza bases distintos o recuantizados, por lo que cambiar de cuantizacion obliga a regenerar el skill.
- La prueba comparativa frente a LoRA se limita a una sola tarea y a una unica GPU; no hay resultados publicados en MMLU, HumanEval, GSM8K ni en comparaciones contra modelos densos de otros autores.
- DTG-MA esta sujeto a una solicitud de patente pendiente y el codigo abierto de cortiq cubre solo una parte del metodo; para uso comercial conviene revisar los terminos de la patente ademas de la licencia Apache 2.0.
- El repositorio muestra 0 descargas y una documentacion en tres idiomas con solo dos ficheros de modelo publicos; se trata de un artefacto muy reciente y poco validado por terceros.
- Idiomas documentados: ingles, ruso y chino; no se garantiza un comportamiento adecuado en castellano u otros idiomas.
- Posible dependencia de la infraestructura `cortiq` y del formato `.cmf`, sin interoperabilidad documentada con los ecosistemas habituales de safetensors o GGUF.

## Enlaces

- Hugging Face: https://huggingface.co/infosave/dtgma-skills
- Perfil del autor: https://huggingface.co/infosave
- Repositorio cortiq y documentacion del metodo: https://github.com/infosave2007/cmf
- Documentacion de skills: https://github.com/infosave2007/cmf/blob/master/docs/SKILLS.md
- Notas sobre patentes: https://github.com/infosave2007/cmf/blob/master/PATENTS.md
- Paquete `cortiq-core` en crates.io: https://crates.io/crates/cortiq-core
- README en ruso y chino: https://huggingface.co/infosave/dtgma-skills/blob/main/README.ru.md y https://huggingface.co/infosave/dtgma-skills/blob/main/README.zh.md
