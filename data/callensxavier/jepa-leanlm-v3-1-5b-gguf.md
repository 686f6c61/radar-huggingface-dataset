# callensxavier/jepa-leanlm-v3-1.5b-gguf

## Resumen

JEPA-LeanLM Edge v3 es una distribucion GGUF en cuantizacion Q8_0 de un modelo de 1.543.714.304 parametros afinado a partir de Qwen/Qwen2.5-Coder-1.5B-Instruct. Lo publica el usuario callensxavier bajo el identificador callensxavier/jepa-leanlm-v3-1.5b-gguf y esta orientado a dos tareas concretas: demostracion automatica de teoremas en Lean 4 y puntuacion de "trampas epistemicas" (epistemic trap scorer) dentro de un bucle de verificacion determinista de dos turnos. El autor lo presenta como la variante ligera de una familia mayor, pensada para ejecutarse en el borde y escalar las obligaciones de prueba dificiles a un prover de 7.600 millones de parametros.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-Coder-1.5B-Instruct, con un total de 1.543.714.304 parametros y un repositorio de 1,6 GB que contiene un unico artefacto GGUF en Q8_0. La innovacion declarada por el autor es el entrenamiento dentro del "null-space" ortogonal definido por P_0 = I - V_0^T V_0, con el objetivo de evitar el olvido catastrofico de las capacidades de prosa general del modelo base mientras se especializa en Lean 4.

La relevancia practica del modelo reside en su integracion con Ollama mediante `ollama run hf.co/callensxavier/jepa-leanlm-v3-1.5b-gguf` y en el patron de verificacion de dos turnos: el modelo propone una solucion en el primer turno y el usuario devuelve la traza del verificador de dominio en el segundo. No se han publicado resultados de benchmarks en la informacion disponible, y el repositorio no registra descargas ni valoraciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unico artefacto publicado) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0-and-agpl-3.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de 1.543.714.304 parametros. El autor declara un entrenamiento realizado dentro del null-space ortogonal P_0 = I - V_0^T V_0, derivado de los teoremas Lean 4 T1 a T26 sin `sorry`, con el objetivo de preservar las capacidades de prosa general del modelo base y evitar el olvido catastrofico. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica destacada es el bucle de verificacion determinista de dos turnos: en el primer turno el modelo genera una propuesta y en el segundo recibe la traza de un verificador de dominio externo (`pytest`, `cargo test`, `gcc -fsanitize=address,undefined`, `lake env lean`, `rusty-SUNDIALS`, `BioPython/GUDHI`, `Qiskit/Stim`) para corregir o confirmar la solucion. El artefacto publicado es `jepa_leanlm_run8a_15b_unified_dual_p0-q8_0.gguf` en Q8_0, con sha256 2e06e062a298b93b54f813728a83aaf5cc2a419d1b4c7e6dae88c1249b76b10b. No se detalla la composicion exacta del dataset de Lean 4 ni el proceso de destilacion o ajuste supervisado empleado.

## Capacidades

- Generacion de texto y razonamiento sobre codigo, heredada del modelo base Qwen2.5-Coder-1.5B-Instruct.
- Demostracion automatica de teoremas en Lean 4 (Lean 4 prover).
- Puntuacion de trampas epistemicas (epistemic trap scorer) para filtrar obligaciones de prueba antes de escalarlas a un prover mayor.
- Verificacion determinista de dos turnos con trazas de verificadores externos de multiples dominios (Python, Rust, C, Lean, bioinformatica, computacion cuantica).
- Integracion con Ollama mediante el comando `ollama run hf.co/callensxavier/jepa-leanlm-v3-1.5b-gguf`.
- Capacidades conversacionales basicas heredadas del modelo base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcial, limitado al bucle de dos turnos descrito por el autor.
- Capacidades multilingues: no disponibles.
- Capacidades especiales: null-space training para preservar prosa general; no se declara vision ni audio.

## Casos de uso

- Demostracion rapida de teoremas en Lean 4 en el borde: el modelo propone pruebas para obligaciones sencillas antes de escalar las dificiles al prover de 7.600 millones de parametros, reduciendo coste computacional en pipelines de formalizacion.
- Filtrado de obligaciones de prueba: actua como epistemic trap scorer para descartar candidatos poco prometedores y priorizar los que merecen un prover mayor.
- Bucle de verificacion en CI para proyectos Lean: se integra con `lake env lean` en el segundo turno para confirmar o corregir la propuesta del primer turno dentro de un pipeline de integracion continua.
- Asistencia a desarrolladores en Rust y C: el modelo puede proponer correcciones y el pipeline devuelve trazas de `cargo test` o `gcc -fsanitize=address,undefined` para cerrar el bucle.
- Verificacion en bioinformatica: con verificadores basados en BioPython/GUDHI, el modelo puede asistir en la generacion y comprobacion de scripts de analisis estructural.
- Verificacion en computacion cuantica: con trazas de Qiskit/Stim, el modelo puede proponer circuitos y comprobar su correccion en el segundo turno.
- Despliegue en dispositivos de borde: al ocupar aproximadamente 1,6 GB en Q8_0, cabe en equipos con recursos limitados y permite ejecucion local sin GPU dedicada de gran tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB para el artefacto Q8_0, mas el overhead del runtime (del orden de 2 a 3 GB en total segun el backend).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM; tambien es viable en CPU.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060 o superiores, e incluso en equipos integrados con suficiente memoria.
- Opciones de despliegue: Ollama (soporte oficial declarado), llama.cpp y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JEPA-LeanLM Edge v3 (este modelo) | 1.543.714.304 | no disponible | Lean 4 prover + epistemic trap scorer | apache-2.0-and-agpl-3.0 | GGUF en Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct (modelo base) | 1.500 millones aprox. | no disponible en esta ficha | Codigo general | Apache 2.0 | safetensors y GGUF |
| Prover de 7.600 millones de la misma familia | 7.600 millones aprox. | no disponible | Lean 4 prover de mayor capacidad | no disponible | referenciado por el autor, no enlazado |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado benchmarks que respalden las capacidades declaradas de demostracion en Lean 4 ni de puntuacion de trampas epistemicas.
- El repositorio registra cero descargas y cero valoraciones, por lo que no existe validacion externa de la comunidad.
- La licencia se declara como "apache-2.0-and-agpl-3.0" y aparece etiquetada como "other" en Hugging Face; es necesario revisar los terminos exactos antes de un uso comercial, ya que la combinacion de Apache 2.0 y AGPL 3.0 impone obligaciones de copyleft sobre el codigo derivado.
- El modelo hereda los sesgos y el riesgo de alucinacion de Qwen2.5-Coder-1.5B-Instruct, agravados en un dominio de formalizacion donde una prueba incorrecta puede parecer valida.
- La longitud de contexto no esta documentada; no se debe asumir la ventana nativa del modelo base sin verificacion.
- Los idiomas soportados no estan declarados; se desconoce el comportamiento en castellano.
- El patron de verificacion de dos turnos exige que el usuario proporcione la traza del verificador; sin ese segundo turno, la calidad de las propuestas no esta garantizada.
- El autor referencia un prover de 7.600 millones de parametros y un archivo Zenodo, pero no se enlazan los pesos de ese prover en la informacion disponible.
- No se documenta soporte de tool calling ni de agentes multi-paso mas alla del bucle de dos turnos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/callensxavier/jepa-leanlm-v3-1.5b-gguf
- Repositorio de adaptadores y recibos: https://huggingface.co/callensxavier/jepa-leanlm-v3
- Archivo Zenodo v2.0.0: https://doi.org/10.5281/zenodo.24868986
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
