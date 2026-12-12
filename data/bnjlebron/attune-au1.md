# bnjlebron/Attune-Au1

## Resumen

Attune-Au1 es un modelo experimental publicado por el usuario bnjlebron sobre la base Qwen4-35B-A3B-FP8, un transformer de tipo mezcla de expertos (MoE) de la familia Qwen4. El autor lo presenta como el mismo modelo base con un pequeno complemento entrenado que modifica dos comportamientos: permite razonar durante mas tiempo en preguntas dificiles y detenerse antes en las faciles (compute adaptativo), y anade la capacidad de estimar cuanto tiempo le llevaria a una persona completar una tarea, ademas de terminar la respuesta por si mismo cuando considera que ha acabado.

El dato de parametros reportado en safetensors es de 56.823.261.843 (unos 56,8 mil millones), coherente con la descripcion del autor de "unos 57B en total": una base MoE de 35B con activacion de aproximadamente 3B (segun el sufijo A3B) mas una tabla de memoria adicional. El repositorio ocupa 60,8 GB e incluye pesos, el complemento entrenado, una version GGUF para llama.cpp y los registros de evaluacion.

Su relevancia es acotada y de caracter exploratorio: no es un modelo de produccion ni un lanzamiento oficial de Qwen, sino una modificacion de investigacion que ilustra tecnicas de razonamiento latente (etiquetas coconut), memoria tipo engram y computo adaptativo. La model card es informal y el propio autor reconoce no haber ejecutado los benchmarks habituales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) derivado de Qwen4-35B-A3B, con complemento de razonamiento latente y tabla de memoria |
| Parametros totales | 56.823.261.843 (aprox. 56,8B) |
| Parametros activos | Aproximadamente 3B (sufijo A3B del modelo base; no confirmado de forma independiente) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (base) y GGUF (version para llama.cpp); no se detallan otros formatos |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B-FP8, una arquitectura de mezcla de expertos con cuantizacion FP8 en los pesos publicados. Sobre esa base, el autor anade un complemento entrenado de menor tamano que introduce dos funciones: computo adaptativo (mayor profundidad de razonamiento en tareas dificiles, menor en las sencillas) y estimacion de tiempo de tarea con terminacion autonoma de la respuesta. Los tags de la model card mencionan razonamiento latente (latent-reasoning), la tecnica coconut, memoria tipo engram y adaptive-compute, aunque no se documenta en detalle el procedimiento de entrenamiento, el volumen de datos ni si hubo RLHF o DPO.

El autor indica que con un parche de aproximadamente 44 MB el modelo recupera hechos posteriores a la fecha de corte de la base, lo que sugiere un mecanismo de memoria externa o tabla de conocimiento inyectada. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni innovaciones de decodificacion mas alla de las mencionadas. La ejecucion requiere un fork especifico de llama.cpp (rama attune-au1).

## Capacidades

- Generacion de texto en ingles con razonamiento de profundidad variable segun la dificultad de la tarea.
- Razonamiento latente sin cadena de pensamiento escrita (la model card reporta 63,7 % frente a 53,3 % en puzzles de razonamiento con un modelo de prueba pequeno).
- Estimacion del tiempo que una persona tardaria en completar una tarea, con formato de salida consistente.
- Terminacion autonoma de la respuesta cuando el modelo considera que ha finalizado.
- Recuperacion de hechos posteriores al corte de la base mediante un parche de memoria de aproximadamente 44 MB.
- Entrada multimodal imagen-texto segun los tags del repositorio (image-text-to-text), aunque no se detalla su alcance.
- Compatibilidad declarada con endpoints (endpoints_compatible) y con llama.cpp mediante un fork especifico.
- Soporte de tool calling y de agentes multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Estimacion de esfuerzo en gestion de proyectos: el modelo puede recibir la descripcion de una tarea y devolver una estimacion de tiempo con formato consistente, util para triaje inicial de tickets o backlog.
- Razonamiento adaptativo en asistentes tecnicos: al ajustar la profundidad de razonamiento a la dificultad, sirve para entornos donde las consultas triviales deben resolverse con baja latencia y las complejas con mas computo.
- Investigacion sobre razonamiento latente: como base para experimentos academicos sobre tecnicas coconut y computo adaptativo, comparando con el modelo base sin el complemento.
- Actualizacion de conocimiento sin reentrenamiento: el parche de memoria permite incorporar hechos recientes en prototipos de asistentes que necesitan informacion posterior al corte de la base.
- Evaluacion de terminacion autonoma: util en pipelines donde el modelo debe decidir por si mismo cuando la respuesta esta completa, reduciendo generacion innecesaria.
- Prototipado multimodal experimental: los tags indican soporte imagen-texto, aprovechable para pruebas de descripcion de imagenes o preguntas sobre contenido visual, siempre con validacion adicional.
- Experimentacion con llama.cpp: la version GGUF y el fork permiten probar el modelo en entornos locales de inferencia sin infraestructura de servidor dedicada.

## Benchmarks y rendimiento

| Prueba | Attune-Au1 | Base sin complemento | Notas |
|---|---|---|---|
| Estimacion de tiempo (16 tareas reservadas) | 100 % con formato correcto y dentro del 20 % | 12,5 % con formato correcto | Segun el autor |
| Puzzles de razonamiento (modelo de prueba pequeno, sin pensamiento escrito) | 63,7 % de acierto | 53,3 % de acierto | Segun el autor |
| Recuperacion de hechos posteriores al corte | Funcional con parche de aprox. 44 MB | No aplica | Sin cifras detalladas |

El autor declara explicitamente no haber ejecutado los benchmarks habituales (MMLU, HumanEval, GSM8K, etc.), por lo que no hay resultados estandar disponibles.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Con 56,8B parametros totales y pesos FP8, la inferencia completa requiere del orden de 57 GB o mas de memoria, sin contar cache KV ni overhead.
- La version GGUF permite cuantizaciones mas agresivas para reducir requisitos, aunque el autor no publica tamanos ni niveles concretos.
- GPU recomendadas: no disponible. Por volumen de pesos, encajan GPU de centro de datos con 80 GB (A100, H100) para FP8; en consumer GPU solo cabria con cuantizacion GGUF agresiva y posible offload a CPU.
- Despliegue: llama.cpp mediante el fork github.com/legobele/llama.cpp (rama attune-au1). No se documenta soporte para vLLM, TGI u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Attune-Au1 | 56,8B totales (aprox. 3B activos) | no disponible | Apache 2.0 | Hugging Face, 158 descargas | Experimental, requiere fork de llama.cpp |
| Qwen4-35B-A3B (base) | 35B (aprox. 3B activos) | no disponible | Apache 2.0 | Hugging Face (Qwen, unsloth) | Modelo de referencia sin el complemento |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos verificados en la informacion proporcionada |

## Limitaciones y advertencias

- Modelo experimental: el autor no ha ejecutado los benchmarks estandar, por lo que no hay evidencia publica de rendimiento general.
- Solo soporta ingles; no se declaran capacidades multilingues.
- La model card es informal y carece de documentacion detallada sobre entrenamiento, datos y evaluacion; el archivo TECHNICAL.md se menciona pero su contenido no esta disponible en la informacion proporcionada.
- Requiere un fork no oficial de llama.cpp, lo que anade riesgo de mantenimiento y compatibilidad.
- Riesgo de alucinacion no cuantificado; las estimaciones de tiempo y los hechos recuperados por el parche de memoria deben validarse en produccion.
- Sesgos conocidos: no disponible.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la naturaleza experimental y la falta de evaluacion desaconsejan su uso en produccion sin validacion exhaustiva.
- El numero de parametros activos (aprox. 3B) se infiere del sufijo del modelo base y no esta confirmado de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/bnjlebron/Attune-Au1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Version GGUF del base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Fork de llama.cpp: https://github.com/legobele/llama.cpp/tree/attune-au1
