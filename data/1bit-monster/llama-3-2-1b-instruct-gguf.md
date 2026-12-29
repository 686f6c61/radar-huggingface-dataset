# 1bit-MONSTER/Llama-3.2-1B-Instruct-GGUF

## Resumen

Repositorio de cuantizacion GGUF en formato Q4_K_M del modelo instructivo Llama-3.2-1B-Instruct de Meta, con 1.235.814.432 parametros. No es una cuantizacion propia: el autor, 1bit-MONSTER, re-aloja sin modificaciones los bytes generados por bartowski en la revision `067b946cf014b7c697f3654f621d577a3e3afd1c`, anadiendo mediciones de rendimiento para su motor de inferencia (1bit engine) sobre hardware AMD Strix Halo.

El interes practico del repositorio radica en esas mediciones y en el aviso de calidad que publica el propio autor: el fichero Q4_K_M alcanza un 90,2 % de coincidencia en top-1 y una KLD media de 0,0337 frente al BF16 oficial, por debajo del umbral interno del 95 % que el autor exige para una cuantizacion "anunciada". Para un modelo de 1B destinado a tareas conversacionales ligeras o a inferencia en CPU/GPU de gama baja, el repositorio sirve como referencia de rendimiento y como advertencia de que conviene preferir Q8_0 o superior si la fidelidad importa.

El repo ocupa 0,8 GB y se publica bajo la Llama 3.2 Community License, con la atribucion "Built with Llama" obligatoria y la restriccion separada de licencia para productos o servicios que superen los 700 millones de usuarios activos mensuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Llama 3.2 1B Instruct); el repo solo contiene pesos GGUF |
| Parametros totales | 1.235.814.432 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unico fichero incluido: `Llama-3.2-1B-Instruct-Q4_K_M.gguf`) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es `meta-llama/Llama-3.2-1B-Instruct`, un transformer decoder-only de la familia Llama 3.2 con 1.235.814.432 parametros. Este repositorio no documenta la arquitectura interna, los datos de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO: esos detalles corresponden a la model card oficial de Meta, no a este re-host.

La unica intervencion tecnica del autor es la cuantizacion Q4_K_M realizada por bartowski, re-alojada byte a byte sin reconvertir ni re-cartificar. El autor anade mediciones de calidad (comparativa contra BF16 sobre 16 ventanas de 512 tokens de wikitext-2 en CPU, 2026-11-29) y de rendimiento con llama.cpp (build `5776842df`, `--device HRX0 -ngl 99`) sobre AMD Ryzen AI Max+ 395 con GPU Radeon 8060S. No se aplica decodificacion especulativa ni tecnicas de atencion lineal: el motor usa la ruta GGUF estandar de llama.cpp.

## Capacidades

- Generacion de texto conversacional en un solo turno o multi-turno (pipeline `conversational`).
- Razonamiento basico e instrucciones en lenguaje natural, propio de un modelo instructivo de 1B.
- Generacion de codigo sencillo y tareas de matematicas elementales (capacidad heredada del modelo base; sin datos de benchmark en este repositorio).
- Compatible con endpoints (tag `endpoints_compatible`), lo que facilita su despliegue en infraestructuras de inferencia estandar.
- Metadatos marcados como `imatrix`, lo que indica que la cuantizacion de bartowski se genero con informacion de matriz de importancia.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Clasificacion y enrutado de texto en local: con 1B de parametros y Q4_K_M, el modelo cabe en CPU y puede etiquetar tickets, correos o comentarios en lote sin salir del equipo; el coste de ~0,5 GB de pesos hace viable procesar miles de entradas por hora.
- Asistente conversacional embebido en aplicaciones de escritorio: el formato GGUF permite cargarlo con llama.cpp y ofrecer respuestas de chat en equipos sin GPU dedicada, con el throughput medido de 230 tok/s de generacion en Strix Halo.
- Generacion de texto corto en pipelines de automatizacion: resumenes de una o dos frases, reescritura de campos, extraccion simple de entidades en flujos batch donde no se requiere razonamiento profundo.
- Prototipado y pruebas de integracion: su tamano reducido lo hace util para validar un pipeline de inferencia (vLLM, llama.cpp, Ollama) antes de sustituir el modelo por uno mayor en produccion.
- Inferencia en dispositivos de gama baja o portatiles AMD Strix Halo: el autor publica mediciones especificas para Ryzen AI Max+ 395 con la ruta `hrx`, lo que permite dimensionar expectativas de latencia antes de desplegar.
- Educacion e investigacion: comparar el efecto de la cuantizacion Q4_K_M frente a Q8_0/BF16 en un modelo pequeno con metricas reproducibles (top-1 y KLD sobre wikitext-2).
- Base para fine-tuning ligero o destilacion: al ser un instructivo de 1B con licencia Llama, puede servir como punto de partida para adaptadores LoRA en tareas acotadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor unicamente reporta metricas de fidelidad de la cuantizacion y de velocidad de inferencia:

| Metrica | Valor | Contexto |
|---|---|---|
| Coincidencia top-1 frente a BF16 | 90,2 % | 16 x 512 tokens de wikitext-2, CPU, 2026-11-29 |
| KLD media frente a BF16 | 0,0337 | Misma medicion |
| Umbral de calidad del autor | 95 % top-1 | El fichero Q4_K_M queda por debajo |
| pp512 (prefill) | 11.412 ± 263 tok/s | AMD Ryzen AI Max+ 395 (Radeon 8060S), llama.cpp build `5776842df` |
| tg128 (generacion) | 230 ± 1,8 tok/s | Misma configuracion, `llama-bench -p 512 -n 128 -r 3` |
| pp512 (backend Vulkan, retirado) | 8.052 tok/s | Medicion de 2026-09 |
| tg128 (backend Vulkan, retirado) | 223 tok/s | Medicion de 2026-09 |

## Requisitos de hardware

- VRAM estimada: el fichero Q4_K_M ocupa aproximadamente 0,8 GB en disco (tamano total del repo); la huella en memoria es del mismo orden con overhead de contexto y buffers de llama.cpp, por lo que cabe con holgura en 1-2 GB de memoria.
- GPU recomendadas: el autor valida sobre AMD Ryzen AI Max+ 395 con Radeon 8060S (ruta HRX del 1bit engine); cualquier GPU con al menos 2 GB de VRAM puede ejecutarlo con `-ngl 99`.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU discreta o integrada moderna (GTX 1050 en adelante, iGPU AMD/Intel con soporte Vulkan, Apple Silicon).
- Opciones de despliegue: llama.cpp (ruta documentada por el autor), 1bit engine (`1bit serve -m Llama-3.2-1B-Instruct-Q4_K_M.gguf --device hrx`), Ollama y otras herramientas compatibles con GGUF; los tags del Hub incluyen `endpoints_compatible`. Soporte de vLLM/TGI para GGUF: no disponible.
- Latencia y throughput: 11.412 tok/s de prefill y 230 tok/s de generacion en Strix Halo segun `llama-bench`; en CPU generica no hay datos publicados en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| 1bit-MONSTER/Llama-3.2-1B-Instruct-GGUF (este) | 1,24 B | no disponible | Llama 3.2 | GGUF Q4_K_M | Re-host de bartowski; 90,2 % top-1 y KLD 0,0337 frente a BF16 |
| bartowski/Llama-3.2-1B-Instruct-GGUF | 1,24 B | no disponible | Llama 3.2 | GGUF (varias cuantizaciones) | Origen de los pesos; ofrece Q8_0 y otras variantes con mayor fidelidad |
| meta-llama/Llama-3.2-1B-Instruct | 1,24 B | no disponible | Llama 3.2 | safetensors (BF16) | Modelo oficial de Meta, referencia de calidad |
| TinyLlama (1,1 B) | 1,1 B | no disponible | Apache-2.0 | GGUF, safetensors | Misma clase de tamano; licencia permisiva sin restriccion de 700M MAU |

## Limitaciones y advertencias

- Calidad de cuantizacion por debajo del umbral del propio autor: 90,2 % de top-1 frente al 95 % que exige para una cuantizacion "anunciada"; recomienda usar Q8_0 o superior si la fidelidad es critica.
- Modelo de 1B parametros: alucinaciones mas frecuentes, escaso razonamiento multi-paso, baja fiabilidad en matematicas y codigo complejo comparado con modelos de 7B o mayores.
- Restricciones de licencia: Llama 3.2 Community License exige la atribucion "Built with Llama"; si el producto o servicio supera los 700 millones de usuarios activos mensuales hace falta una licencia separada de Meta. Ademas se aplica la Acceptable Use Policy, que no esta incluida en el repo.
- Los datos de idiomas, contexto y pipeline no se publican en este repositorio; hay que consultar la model card oficial de Meta para esos detalles.
- Los benchmarks de rendimiento son de una unica medicion sobre una maquina compartida (Strix Halo, 2026-11-27) y con un backend distinto del actual (Vulkan retirado), por lo que no son extrapolables a otros equipos.
- Al ser un re-host sin re-cuantizar, no incorpora correcciones ni mejoras sobre el fichero original de bartowski.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/Llama-3.2-1B-Instruct-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Cuantizacion original de bartowski: https://huggingface.co/bartowski/Llama-3.2-1B-Instruct-GGUF
- Licencia Llama 3.2: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct/blob/main/LICENSE.txt
- Acceptable Use Policy de Llama 3.2: https://www.llama.com/llama3-2/use-policy/
- Motor 1bit (GitHub, Apache-2.0): https://github.com/1bit-MONSTER/engine
- Guia de Strix Halo: https://1bit.gg/strix-halo.html
- Modelos medidos: https://1bit.gg/models.html
- Metodologia de medicion: https://1bit.gg/bench.html
- Notas semanales del laboratorio: https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
- Perfil del autor: https://huggingface.co/1bit-MONSTER
