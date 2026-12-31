# balllvin/NOCA-1.0-E2B

## Resumen
NOCA-1.0-E2B es un modelo multimodal orientado a agentes de computer use y browser use, desarrollado por el usuario balllvin como fine-tuning de google/gemma-4-E2B-it para el framework NVIDIA/NOCA. Resuelve el problema de controlar navegador y GUI mediante ciclos de razonamiento y llamadas a herramientas a partir de instrucciones en lenguaje natural e imagenes de pantalla.

Es relevante porque combina un modelo base pequeno (E2B) con adaptadores LoRA especificos para tareas de agente, y se distribuye tambien en GGUF para inferencia local en GPU y Apple Silicon. Segun la model card, en una sola Apple M5 Pro con NOCA-1.0-E2B-UD-Q4_K_XL alcanza 112,3 tok/s en un flujo unico con 5 GB de RAM y 872 tok/s sostenidos con 64 agentes en paralelo en 25 GB de RAM.

El repositorio contiene los pesos fusionados FP32-merged BF16 y dos adaptadores PEFT independientes (adapters/stage_b_lora y adapters/balanced_polish_320). La licencia declarada es Apache 2.0 y el unico idioma soportado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base gemma4, multimodal image-text-to-text; adaptacion mediante LoRA/PEFT) |
| Parametros totales | no disponible (etiqueta E2B del modelo base; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (incluido UD-Q4_K_XL en el repo balllvin/NOCA-1.0-E2B-GGUF); pesos fusionados en BF16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, PEFT LoRA, GGUF |

## Arquitectura y entrenamiento
La ficha del repositorio no detalla la arquitectura interna mas alla de que el modelo deriva de google/gemma-4-E2B-it, un modelo multimodal de entrada imagen-texto. Sobre esa base se han entrenado adaptadores LoRA en al menos dos etapas (adapters/stage_b_lora y adapters/balanced_polish_320), que se distribuyen por separado junto con los pesos fusionados en BF16.

No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El autor referencia el framework NVIDIA/NOCA como destino de inferencia, con un runner propio (noca-e2b-infer v1.9.2) usado en las demostraciones. Tampoco se documentan innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal.

## Capacidades
- Generacion de texto y razonamiento multimodal a partir de imagenes de pantalla y texto.
- Computer use y browser use: ejecucion de acciones sobre interfaces graficas y navegador.
- Tool calling / function calling: las demos registran 5 llamadas a herramienta en un flujo y 218 en 64 agentes en paralelo, con 0 errores.
- Razonamiento multi-paso y comportamiento de agente: verificacion de datos en paginas vivas (GitHub, arXiv, MDN, documentacion de Python y Rust).
- Soporte de entrada imagen-texto (pipeline image-text-to-text).
- Multilingue: no disponible; solo se declara ingles (en).
- Capacidades especiales: ningun modo thinking ni audio documentado.

## Casos de uso
- Automatizacion de navegador para extraccion y verificacion de datos: el modelo abre URLs, lee la pagina renderizada y responde preguntas sobre su contenido, util para auditorias de documentacion o comprobaciones de fuentes.
- Agentes de computer use en escritorio: control de aplicaciones GUI mediante capturas de pantalla y acciones, adecuado en entornos donde no existe API.
- Monitorizacion de repositorios y paginas de proyecto: consulta de estrellas, issues y pull requests de GitHub en tareas programadas, como muestra el ejemplo de la model card sobre NVIDIA/NOCA.
- Ejecucion masiva de comprobaciones paralelas: con 64 agentes simultaneos en una sola maquina y 0 fallos de herramienta en la demo, encaja en tareas de QA de documentacion o validacion de enlaces.
- Despliegue local en portatiles Apple Silicon: con GGUF UD-Q4_K_XL y 5 GB de RAM en un flujo unico, permite prototipar agentes sin GPU dedicada.
- Integracion en pipelines de agentes con tool calling: el formato LoRA/PEFT y los pesos fusionados permiten cargarlo desde codigo Python junto al framework NOCA para tareas de navegacion reproducible.
- Pruebas de regresion de interfaces web: el modelo puede recorrer paginas y verificar elementos visibles como paso previo a tests E2E.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

Las unicas metricas aportadas son de rendimiento de inferencia en la demo: 112,3 tok/s en un flujo unico (25,92 s, 5 llamadas a herramienta, 0 errores) y 872 tok/s sostenidos con pico de 1.368 tok/s en 64 agentes paralelos (164,77 s, 218 llamadas, 0 fallos), ambos en una Apple M5 Pro con NOCA-1.0-E2B-UD-Q4_K_XL.

## Requisitos de hardware
- VRAM/RAM estimada: 5 GB de RAM en inferencia cuantizada Q4_K_XL para un flujo unico; 25 GB para 64 agentes en paralelo (segun la model card).
- GPU recomendadas: no se especifican modelos de GPU dedicada; las pruebas se hicieron en Apple M5 Pro (Apple Silicon).
- Cabe en GPU de consumo: si, en formato GGUF cuantizado segun los datos de RAM aportados; no hay cifras para GPU NVIDIA concretas.
- Opciones de despliegue: runner noca-e2b-infer v1.9.2, formato GGUF (compatible con llama.cpp/Ollama segun el formato, aunque no se confirma explicitamente), y carga PEFT/LoRA desde Python; no se mencionan vLLM ni TGI.
- Latencia y throughput: 25,92 s para el flujo unico de 5 llamadas; 164,77 s para 64 agentes; throughput de 112,3 tok/s y 872 tok/s sostenidos respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NOCA-1.0-E2B | no disponible (base E2B) | no disponible | 112,3 tok/s en flujo unico (M5 Pro, Q4) | apache-2.0 | Hugging Face (repo principal y GGUF) |
| google/gemma-4-E2B-it | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face (modelo base) |

No se dispone de datos de otros modelos comparables de la misma categoria de computer use local.

## Limitaciones y advertencias
- Solo ingles: la model card declara unico idioma en; no hay evaluacion de otros idiomas.
- Alucinacion: al ser un agente que verifica datos en paginas vivas, existe riesgo de respuestas incorrectas si la pagina cambia o no carga; no se documentan tasas de error fuera de las demos.
- Sesgos: no se documentan sesgos conocidos ni evaluaciones de seguridad.
- Longitud de contexto no disponible: limita el diseno de conversaciones largas o paginas muy extensas.
- Restricciones de licencia: Apache 2.0 en este repo, pero el uso comercial depende tambien de los terminos del modelo base google/gemma-4-E2B-it, que no se detallan aqui.
- Caveats de produccion: las metricas de rendimiento provienen de una demo en Apple M5 Pro con Q4_K_XL; no hay datos para GPU NVIDIA ni para precisiones altas. El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos de la etiqueta E2B.
- Dependencia de framework: el modelo esta afinado para NVIDIA/NOCA y el runner noca-e2b-infer; fuera de ese entorno el comportamiento de las llamadas a herramienta puede variar.

## Enlaces
- Hugging Face: https://huggingface.co/balllvin/NOCA-1.0-E2B
- GGUF: https://huggingface.co/balllvin/NOCA-1.0-E2B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Framework NOCA: https://github.com/NVIDIA/NOCA
- Demo: https://huggingface.co/balllvin/NOCA-1.0-E2B/resolve/main/media/noca_e2b_demo.mp4
- Poster: https://huggingface.co/balllvin/NOCA-1.0-E2B/resolve/main/media/noca_e2b_poster.png
