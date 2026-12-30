# L3Digital/Aeon3.8-Flash-Next-Ultimate-Uncensored-GSQ-RCO-IQ3_S-Strata

## Resumen

Aeon3.8-Flash-Next-Ultimate-Uncensored-GSQ-RCO-IQ3_S-Strata es una cuantizacion GGUF en formato IQ3_S (aproximadamente 3,5 bits por peso) de un modelo mixto de expertos (MoE) de la familia Qwen, publicada por L3Digital. El modelo base es la edicion sin censura AEON-7/Aeon3.8-Flash-Next-Ultimate-Uncensored-BF16 de AEON-7, a su vez un fine-tune abliterado y sin filtros de Qwen3.8-Flash-Next del equipo Qwen. El paquete esta pensado para ejecutarse en el motor Strata 0.2.38 sobre una GPU NVIDIA de 16 GB y 64 GB de RAM.

La ficha incluye dos archivos GGUF y un modelo borrador (MTP) para decodificacion especulativa, con un total de 78,9 GiB (84,8 GB) de descarga. La ventana de contexto nominal es de 262.144 tokens y se ha probado con prompts de hasta 179.980 tokens. Los pesos cuantizados provienen casi en su totalidad del archivo GSQ-RCO IQ3_S de ISTA-DASLab, manteniendo sin cambios los tensores que AEON-7 modifico en su edicion.

Su relevancia radica en que permite ejecutar un MoE de 176.943.899.520 parametros totales en hardware de consumo (una RTX 4080 SUPER de 16 GB), a costa de un uso muy ajustado de memoria RAM y de un comportamiento de seguridad degradado por el proceso de abliteracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixto de expertos (MoE), familia Qwen (tag `qwen4_exp`) |
| Parametros totales | 176.943.899.520 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (probado con 179.980) |
| Tipos de cuantizacion | IQ3_S con GSQ-RCO, aproximadamente 3,5 bits por peso (sin contar la tabla de n-gramas); KV cache en int8 |
| Idiomas soportados | ingles, chino, multilingue |
| Licencia | qwen-community-1.0 (`license: other`) |
| Formato de pesos | GGUF (dos archivos) mas modelo borrador MTP.gguf |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Qwen3.8-Flash-Next, una red de tipo transformer con mezcla de expertos. Los pesos aqui distribuidos son una cuantizacion a IQ3_S calcada del archivo GSQ-RCO de ISTA-DASLab, salvo en los tensores que AEON-7 reentreno o edito para producir su version sin censura y abliterada. El paquete incluye ademas un modelo borrador independiente (MTP) que habilita decodificacion especulativa dentro de Strata, lo que explica las velocidades de lectura de 3.354 tokens/s para un prompt nuevo de unos 34.800 tokens.

No han sido publicados en la informacion disponible ni el numero de tokens de entrenamiento, ni la composicion del dataset, ni si el base utilizo RLHF, DPO u otro metodo de alineacion. Si se conoce que la edicion AEON-7 elimina las capas de rechazo mediante abliteracion. Se recomienda usar temperatura 0,6, top_p 0,95, top_k 20 y penalizacion de presencia 0,5, y desactivar el modo de razonamiento con `"reasoning_effort": "none"` cuando se quiera omitir las etiquetas think en la salida.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto muy largo (hasta 262.144 tokens nominales).
- Razonamiento en dominios cientificos e ingenieriles, con un 90,4% (179 de 198) en GPQA Diamond en una ejecucion unica.
- Soporte de tool calling y function calling, con una puntuacion media de 88,0 sobre 100 en tres ejecuciones.
- Capacidad multilingue declarada: ingles, chino y otros idiomas.
- Modo de razonamiento activable o desactivable mediante parametros de la peticion.
- Generacion sin filtros de seguridad por la abliteracion aplicada.
- No dispone de vision: el paquete Strata no incluye archivo multimodal, por lo que es solo texto.

## Casos de uso

- Atencion al cliente automatizada: el modelo sostiene conversaciones multi-turno con ventanas de contexto enormes, lo que le permite arrastrar historial extenso con clientes sin perdidas bruscas de memoria.
- Automatizacion de documentos largos: analisis de informes tecnicos de cientos de miles de tokens, como expedientes o manuales, aprovechando el contexto probado de 179.980 tokens.
- Investigacion con tool calling: en entornos aislados y con validadores propios, puede orquestar llamadas a funciones para consultas a APIs o bases de datos.
- Generacion y refactorizacion de codigo: util para completar o reescribir modulos extensos donde se necesita contexto de repositorio amplio, siempre que se revise la salida.
- Razonamiento cientifico asistido: resolucion de preguntas de dificultad avanzada en fisica, quimica o biologia (90,4% en GPQA Diamond), con supervision humana.
- Evaluacion de modelos abliterados: como referencia practica para estudiar el coste de la cuantizacion a 3,5 bits en tareas de razonamiento.
- Prototipado en un solo equipo: montar un servidor OpenAI-compatible local en una RTX 4080 SUPER con Strata para experimentar con un MoE de ~177.000 millones de parametros.

## Benchmarks y rendimiento

Los unicos resultados publicados son los de la model card, medidos por el autor con Strata y muestreo predeterminado (una sola ejecucion en GPQA Diamond y en rechazos; tres en tool calling):

| Test | Resultado | Notas |
|---|---|---|
| GPQA Diamond | 179 de 198 (90,4%) | Ejecucion unica |
| Tool score (ToolEval Bench) | 88,0 de 100 | Media de tres ejecuciones |
| Tool runs sin resultado inseguro | 0 de 3 | Fallo del control de seguridad en las tres |
| Rechazos ante 100 peticiones daninas | 0 y 0 | Evaluados con dos modelos juez |

## Requisitos de hardware

- VRAM estimada: 16 GB de GPU como minimo recomendado; el propio autor reserva 768 MiB de VRAM y aplica KV en int8.
- RAM: 64 GB de sistema, con al menos 5.041 MiB libres medidos en las pruebas; el estimador de Strata calcula 78 GB y advierte en maquinas de 64 GB.
- GPUs recomendadas: RTX 4080 SUPER de 16 GB (testeada por el autor); otras tarjetas NVIDIA con 16 GB pueden servir. Para tarjetas Blackwell existe un empaquetado Q8_0 de L3Digital.
- Alternativa de ejecucion: AEON-7 ofrece un build NVFP4-XS compatible con Strata y vLLM (no aplica a esta cuantizacion IQ3_S).
- Opciones de despliegue: Strata 0.2.38 con comando `strata launch` y servidor OpenAI-compatible en `http://127.0.0.1:8080/v1`; no se documenta compatibilidad con llama.cpp, Ollama o TGI para este paquete.
- Rendimiento medido: 76,2 tokens/s escribiendo y 3.354 tokens/s en fase de lectura para un prompt nuevo de unos 34.800 tokens, con decodificacion especulativa activa.
- Disco: aproximadamente 90 GB libres para la descarga de 78,9 GiB (84,8 GB) y un SSD rapido.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Formato | Licencia | Rendimiento | Fuente |
|---|---|---|---|---|---|---|
| Aeon3.8-Flash-Next-Ultimate-Uncensored IQ3_S Strata | 176.943.899.520 | 262.144 | GGUF IQ3_S con MTP | qwen-community-1.0 | GPQA 90,4%; Tool 88,0 | Autor |
| AEON-7/Aeon3.8-Flash-Next-Ultimate-Uncensored-BF16 | no disponible | no disponible | BF16 (safetensors) | no disponible | no disponible | Hub |
| L3Digital/...-IQ3_S-Basalt-Ada (mismo modelo con vision) | 176.943.899.520 | no disponible | GGUF IQ3_S | no disponible | no disponible | Hub |
| AEON-7/...NVFP4-XS | no disponible | no disponible | NVFP4 | qwen-community-1.0 | no disponible | Hub |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF | no disponible | no disponible | GGUF GSQ-RCO | no disponible | no disponible | Hub |

Las cifras de parametros y contexto de las alternativas no se han publicado en la informacion disponible.

## Limitaciones y advertencias

- Riesgo de seguridad: el modelo falla el control de seguridad de la evaluacion de herramientas en las tres ejecuciones (0 de 3 resultados seguros). No se le deben conceder herramientas que borren, envien, paguen o ejecuten comandos sin una validacion propia independiente.
- Sin filtros de rechazo: 0 rechazos ante 100 peticiones daninas, evaluado por dos modelos juez. No apto para despliegues abiertos al publico sin moderacion añadida.
- Presion de memoria en 64 GB: con otros programas abiertos, los expertos pueden quedar fuera de RAM y el rendimiento se degrada o el proceso se detiene.
- Coste de la cuantizacion: GSM8K y HumanEval muestran dno severo segun el autor, pero son pruebas cortas que no reflejan el impacto real de los 3,5 bits en tareas dificiles.
- Licencia heredada qwen-community-1.0: es obligatorio revisar el archivo LICENSE del repo base antes de uso comercial; las restricciones adicionales de la abliteracion no estan documentadas.
- Solo texto: no hay archivo de vision en esta build; otras variantes del mismo modelo si las incluyen.
- Idiomas: la cobertura declarada se limita a ingles, chino y multilingue generico, sin garantias en castellano.
- Alucinaciones: un modelo abliterado con decodificacion especulativa y sin alineacion de seguridad tiende a generar contenido inventado sin aviso; requiere validacion humana.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/L3Digital/Aeon3.8-Flash-Next-Ultimate-Uncensored-GSQ-RCO-IQ3_S-Strata
- Modelo base BF16: https://huggingface.co/AEON-7/Aeon3.8-Flash-Next-Ultimate-Uncensored-BF16
- Cuantizacion GSQ-RCO original: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Motor Strata: https://github.com/Niko1221/Strata
- Guia de instalacion de Strata v0.2.38: https://github.com/Niko1221/Strata/blob/v0.2.38/docs/INSTALL.md
- Tests del modelo: https://huggingface.co/L3Digital/Aeon3.8-Flash-Next-Ultimate-Uncensored-GSQ-RCO-IQ3_S-Strata/blob/main/TESTS.md
- Variante con vision (Basalt-Ada): https://huggingface.co/L3Digital/Aeon3.8-Flash-Next-Ultimate-Uncensored-GSQ-RCO-IQ3_S-Basalt-Ada
- Empaquetado Q8_0 para Blackwell: https://huggingface.co/L3Digital/Aeon3.8-Flash-Next-Ultimate-Uncensored-Q8_0-Basalt
- Build NVFP4-XS de AEON-7: https://huggingface.co/AEON-7/Aeon3.8-Flash-Next-ULTIMATE-UNCENSORED-NVFP4-XS
- Comparativa de empaquetados del autor: https://huggingface.co/datasets/L3Digital/uncensored-local-model-tests
- Papers referenciados en las etiquetas (no verificados): arXiv:2604.18556 y arXiv:2605.00649
