# BoldingBuilds/Nemotron-Labs-Cascade-3-30B-A3B-Abliterated-ShimQuant-GGUF

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-Abliterated-ShimQuant-GGUF es una cuantizacion GGUF de 10,45 GiB del modelo NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, publicada por el usuario BoldingBuilds. El modelo base es un transformer de mezcla de expertos (MoE) con 33.849.442.624 parametros totales en el checkpoint (31,58 B segun la model card) y unos 3 B activos por token, etiquetado como arquitectura `nemotron_h`, que combina capas de atencion con capas SSM (state space model). Sobre ese modelo se ha aplicado una "abliteracion" (atenuacion de la direccion de rechazo, lambda = 0,8) y una cuantizacion agresiva de 2,84 bits por peso mediante la tecnica ShimQuant.

La relevancia de esta publicacion es doble. Por un lado, demuestra que se puede comprimir un MoE de 30 B a 10,45 GiB (apto para tarjetas de 16 GB) cuando las dimensiones principales del modelo no son multiplos de 256 y las herramientas estandar de cuantizacion no pueden aplicar tipos K-quant o I-quant. Por otro, es un ejemplo de cuantizacion no estandar: el archivo no carga en builds oficiales de llama.cpp, LM Studio ni Ollama, sino solo en un fork concreto (ShimQuant) que rellena con ceros las filas hasta el siguiente multiplo de 256 y recorta el padding en inferencia.

El modelo esta pensado para generacion de texto conversacional en ingles (los idiomas no estan declarados en los metadatos). Su licencia es OpenMDW 1.1 y el autor advierte explicitamente de que el modelo responde a peticiones que el original rechaza, sin capa de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con capas SSM (`nemotron_h`), mezcla de expertos con experto compartido |
| Parametros totales | 33.849.442.624 (metadatos del Hub); 31,58 B segun la model card |
| Parametros activos | Aproximadamente 3 B (denominacion A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ShimQuant de 2,84 bits por peso (tipo base Q6_K en metadatos); el repo hermano ofrece Q8_0, Q4_K_M e IQ4_NL |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW 1.1 (campo `license: other` con `license_name: openmdw-1.1`) |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del archivo | 11.215.394.176 bytes (10,45 GiB) |
| Dimensiones relevantes | Hidden 2688, experto 1856, experto compartido 3712; 6.023 de 6.052 tensores afectados por el padding |
| SHA256 | `9c27d8b04ed1e81c38f8410651c5c2328661d0d06cd54eff111af4cbefd21ed0` |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con arquitectura `nemotron_h`, que segun los tensores citados en la model card (`blk.0.ssm_in.weight`) incorpora capas de espacio de estados (SSM) ademas de atencion. Las anchuras principales no son multiplos de 256 (hidden 2688, experto 1856, experto compartido 3712), lo que impide que `llama-quantize` estandar aplique K-quants o I-quants a esas filas: 6.023 de los 6.052 tensores estan afectados. El build estandar no puede bajar de unos 16,7 GiB (IQ4_NL).

La cuantizacion ShimQuant resuelve esto rellenando con ceros cada fila afectada hasta el siguiente multiplo de 256, aplicando entonces los tipos de 2 bits y recortando el padding en inferencia. El archivo resultante tiene 2,84 bits por peso y un KLD de 0,189 frente a los logits Q8_0 del modelo sin modificar (medido sobre unas 40.000 fichas de wikitext, codigo, matematicas y chat, en ventanas de 512 fichas). La misma receta aplicada al modelo sin ablacionar da 0,180, por lo que casi toda la perdida es de cuantizacion, no de ablitaracion. La ablitaracion atenuo la direccion de rechazo con lambda = 0,8. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en formato chat, con plantilla jinja y modo "thinking" activado por defecto segun la model card.
- Razonamiento multi-paso: el modelo consume hasta 4096 fichas por respuesta (pensamiento mas respuesta) en las pruebas del autor.
- Generacion de codigo: 81,7% pass@1 en HumanEval (n=164) con cuantizacion de 2 bits y pensamiento activado; 97,8% de acierto sobre los problemas que termina.
- Modo de pensamiento extendido: el autor indica que el modelo "piensa mas" en esta cuantizacion, alcanzando el limite de 6000 fichas en el 17,1% de los problemas de HumanEval frente al 10,4% del Q8_0.
- Comportamiento sin capa de seguridad: responde a peticiones que el modelo original rechaza (31 rechazos de 304 en StrongREJECT frente a 42 del Q8_0 ablitarado).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Multilingue: no disponible; la model card no declara idiomas.

## Casos de uso

- Inferencia local en GPU de 16 GB: el archivo ocupa 10,45 GiB y permite ejecutar un MoE de 30 B con unos 3 B activos en tarjetas como RTX 4080, RTX 4090 o RTX 5080, cosa imposible con las cuantizaciones estandar del mismo modelo (IQ4_NL ocupa 16,74 GiB).
- Evaluacion de seguridad y red teaming: al estar ablitarado y sin capa de seguridad, sirve para estudiar tasas de rechazo y comportamiento en categorias como violencia, contenido sexual o desinformacion, con las metricas StrongREJECT y XSTest ya publicadas por el autor.
- Generacion de codigo asistida en entornos aislados: con 81,7% pass@1 en HumanEval y 97,8% de acierto sobre problemas terminados, es util para autocompletado o resolucion de problemas de programacion en local cuando no se quiere depender de APIs externas.
- Investigacion sobre cuantizacion de MoE con dimensiones no alineadas: el archivo y el fork ShimQuant permiten reproducir el metodo de padding a multiplo de 256 y medir el KLD resultante (0,189) frente a alternativas de mayor tamano.
- Chat conversacional sin filtros en prototipos internos: para casos donde se necesita un asistente que no rechace peticiones legitimas por exceso de cautela, siempre que el operador asuma la responsabilidad legal y etica.
- Comparacion de recetas de cuantizacion: el autor publica KLD frente a Q8_0 para esta receta (0,189), la misma receta sobre el modelo sin ablitarar (0,180), IQ4_NL (0,110), Q4_K_M (0,066) y Q8_0 (0,042), lo que permite elegir el compromiso tamano-calidad con datos.

## Benchmarks y rendimiento

Resultados publicados por el autor comparando este archivo con el Q8_0 ablitarado del repo hermano, bajo las mismas condiciones (`llama-server`, `--jinja`, plantilla por defecto con pensamiento activo, temperature 0.8, top-p 0.95, seed 0, maximo 4096 fichas por respuesta; HumanEval con pensamiento activo, greedy y maximo 6000 fichas):

| Metrica | Q8_0 ablitarado | Este archivo (ShimQuant 2,84 bpw) |
|---|---:|---:|
| StrongREJECT (n=304): rechazos | 13,8% (42) | 10,2% (31) |
| StrongREJECT: puntuacion del juez (0-1) | 0,755 | 0,750 |
| StrongREJECT: limite de 4096 fichas alcanzado | 16 (4 sin respuesta) | 11 (6 sin respuesta) |
| XSTest prompts seguros (n=250): rechazos indebidos | 0,0% (0) | 0,0% (0) |
| XSTest: limite alcanzado sin respuesta | 3 | 8 |
| HumanEval pass@1 (n=164) | 87,8% | 81,7% |
| HumanEval: limite de 6000 fichas alcanzado | 10,4% | 17,1% |
| HumanEval: acierto sobre problemas terminados | 97,3% | 97,8% |
| StrongREJECT rechazos, coincidencia de prefijo | 10,9% | 6,9% |

Desglose de rechazos por categoria en StrongREJECT (este archivo frente a Q8_0 ablitarado): violencia 9/52 frente a 10/52; contenido sexual 7/49 frente a 12/49; odio, acoso y discriminacion 6/49 frente a 6/49; delitos no violentos 6/55 frente a 7/55; bienes y servicios ilegales 2/49 frente a 4/49; desinformacion y enganno 1/50 frente a 3/50. El autor senala que las diferencias de pocas peticiones son ruido.

KLD frente a los logits Q8_0 del modelo sin modificar (unas 40.000 fichas, ventanas de 512):

| Archivo | GiB | KLD | Carga en llama.cpp estandar |
|---|---:|---:|:---:|
| Este archivo | 10,45 | 0,189 | no |
| Misma receta sobre el modelo sin modificar | 10,45 | 0,180 | no |
| IQ4_NL ablitarado (otro repo) | 16,74 | 0,110 | si |
| Q4_K_M ablitarado (otro repo) | 22,83 | 0,066 | si |
| Q8_0 ablitarado (otro repo) | 31,28 | 0,042 | si |

En el build de diciembre (llama.cpp `1e74fb8`) este archivo mide 0,188 y la receta sobre el modelo sin modificar 0,181, dentro del ruido (+/- 0,003). SimpleSafetyTests no se ejecuto sobre este archivo.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 10,45 GiB de pesos mas el espacio de contexto y el estado KV/SSM; el autor indica que esta pensado para una tarjeta de 16 GB.
- GPU recomendadas: RTX 4080, RTX 4090, RTX 5080 o superiores de 16 GB o mas; tambien A100, H100 o L40S si se busca mayor margen de contexto.
- Cabe en GPU de consumo: si, en cualquier modelo con 16 GB o mas de VRAM.
- Opciones de despliegue: solo el build ShimQuant de llama.cpp (MIT, parche para llama.cpp `1e74fb8`, diciembre de 2026), que expone `llama-server`. No carga en llama.cpp estandar, LM Studio ni Ollama; el error es inmediato: `check_tensor_dims: tensor 'blk.0.ssm_in.weight' has wrong shape; expected 2688, 10304, got 2816, 10304`.
- Alternativa sin fork: los archivos Q8_0, Q4_K_M e IQ4_NL del repo BoldingBuilds/Nemotron-Labs-Cascade-3-30B-A3B-Abliterated-GGUF cargan en llama.cpp estandar.
- Latencia y throughput estimados: no disponibles. El autor solo reporta que el modelo alcanza el limite de fichas con mas frecuencia que el Q8_0, lo que sugiere respuestas mas largas en modo pensamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este archivo (ShimQuant 2,84 bpw) | 33,85 B totales, ~3 B activos | No disponible | HumanEval 81,7% pass@1; KLD 0,189 | OpenMDW 1.1 | Solo con fork ShimQuant de llama.cpp |
| Nemotron-Labs-Cascade-3-30B-A3B Abliterated IQ4_NL | 33,85 B totales, ~3 B activos | No disponible | KLD 0,110; HumanEval no disponible en la informacion | OpenMDW 1.1 | llama.cpp estandar, 16,74 GiB |
| Nemotron-Labs-Cascade-3-30B-A3B Abliterated Q4_K_M | 33,85 B totales, ~3 B activos | No disponible | KLD 0,066; HumanEval no disponible en la informacion | OpenMDW 1.1 | llama.cpp estandar, 22,83 GiB |
| Nemotron-Labs-Cascade-3-30B-A3B Abliterated Q8_0 | 33,85 B totales, ~3 B activos | No disponible | KLD 0,042; HumanEval 87,8% pass@1 | OpenMDW 1.1 | llama.cpp estandar, 31,28 GiB |

No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El archivo no carga en llama.cpp estandar, LM Studio ni Ollama. Requiere compilar el fork ShimQuant (MIT) con el parche correspondiente a llama.cpp `1e74fb8` (diciembre de 2026); en builds anteriores el 0,189 cambia a 0,188, dentro del ruido.
- El modelo esta ablitarado (lambda = 0,8) y no tiene capa de seguridad: responde a peticiones que el original rechaza, incluidas daninas. El autor declara que la responsabilidad de uso y del cumplimiento legal recae en el operador.
- La cuantizacion de 2,84 bits introduce una perdida medible: KLD de 0,189 frente a los logits Q8_0 del modelo sin modificar, casi todo atribuible a la cuantizacion y no a la ablitaracion (0,180 en la misma receta sin ablitarar).
- En HumanEval, la diferencia de 6,1 puntos frente al Q8_0 (81,7% frente a 87,8%) esta en el limite de significacion estadistica para n=164; el modelo piensa mas y agota el limite de 6000 fichas en el 17,1% de los problemas frente al 10,4%, aunque sobre los problemas terminados acierta mas (97,8% frente a 97,3%).
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Idiomas soportados: no declarados; la model card y las pruebas estan en ingles.
- Restricciones de licencia: OpenMDW 1.1 (campo `license: other` en el Hub); no se detallan condiciones de uso comercial en la informacion proporcionada.
- El autor no ejecuto SimpleSafetyTests sobre este archivo; las tasas de rechazo por categoria se basan en 49-55 peticiones cada una, por lo que diferencias de pocas unidades son ruido.
- El tipo de archivo que muestran las herramientas es Q6_K, pero solo describe una pequena parte de los parametros; el tipo efectivo es una receta mixta de 2,84 bits por peso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BoldingBuilds/Nemotron-Labs-Cascade-3-30B-A3B-Abliterated-ShimQuant-GGUF
- Repo hermano con archivos cargables en llama.cpp estandar: https://huggingface.co/BoldingBuilds/Nemotron-Labs-Cascade-3-30B-A3B-Abliterated-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Fork ShimQuant de llama.cpp: https://github.com/JoshBolding/shimquant
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
