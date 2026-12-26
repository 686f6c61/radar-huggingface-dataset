# brightonliuzZ/qwen3-8b-go-v6b

## Resumen

Qwen3-8B Go v6b es un ajuste fino (SFT) del modelo Qwen/Qwen3-8B, desarrollado por el usuario brightonliuzZ, especializado en jugar al Go (baduk) en tableros de 9×9. El modelo no se plantea como asistente conversacional general, sino como un generador de jugadas: para cada posición enumera los grupos del tablero, identifica los que están en peligro, compara hasta tres movimientos y elige uno. Se distribuye como archivo GGUF cuantizado en Q4_K_M, con un tamaño de repositorio de 5,0 GB, lo que facilita su despliegue en hardware de consumo.

Su relevancia radica en el enfoque híbrido del entrenamiento: dos fases supervisadas, una primera con preguntas de reglas respondidas por un motor de reglas y una segunda con posiciones etiquetadas por KataGo. El modelo debe cargarse con el prompt exacto que construye un proxy GTP (`gtp_proxy_v6`), e incluye la lista de movimientos legales. El modo think de Qwen3 está desactivado, tal como en el entrenamiento. Con 8.190.735.360 parámetros en pesos completos y licencia Apache 2.0, es un ejemplo de cómo adaptar un LLM de propósito general a un dominio de juego de reglas estrictas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (basada en Qwen/Qwen3-8B, no se detalla en la model card) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (único archivo publicado) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer decoder-only de 8.190.735.360 parámetros, al que se aplica un ajuste fino supervisado en dos etapas. En la primera etapa, las preguntas sobre reglas se responden mediante un motor de reglas; en la segunda, las posiciones se etiquetan con KataGo, el motor de Go de referencia en IA. El objetivo es que el modelo, antes de emitir una jugada, razone explícitamente sobre los grupos del tablero, los que están en riesgo y la comparación de hasta tres movimientos candidatos.

La model card no detalla hiperparámetros, número de tokens de entrenamiento ni composición exacta del dataset, más allá de indicar las dos fases descritas. El chat template incluido mantiene desactivado el modo think de Qwen3 para reproducir las condiciones de entrenamiento. El código, el método y todas las mediciones se publican en el repositorio GitHub KataGo-LLM-Team. Existe también un adaptador LoRA del mismo modelo en el repositorio grpo-go-checkpoints (carpeta v6b), aunque la model card no describe con detalle su entrenamiento.

## Capacidades

- Generación de jugadas legales de Go en tableros de 9×9: en 150 partidas medidas no hubo movimientos ilegales.
- Razonamiento estructurado sobre la posición: listado de grupos, identificación de grupos en peligro y comparación de hasta tres movimientos candidatos.
- Interpretación de prompts específicos con la lista de movimientos legales, construidos por el proxy GTP.
- Generación de texto en inglés como idioma declarado, orientada a este dominio, no a conversación general.
- Integración con programas de Go a través de GTP mediante `gtp_proxy_v6` (probado con LM Studio y `llama-server`).
- No dispone de soporte documentado de tool calling, function calling, agentes ni visión.

## Casos de uso

- Exploración del juego del Go con un LLM: el modelo permite experimentar con la integración de modelos de lenguaje en motores de Go a través de GTP, usando `gtp_proxy_v6` como puente con programas de tablero.
- Investigación en ajuste fino de dominio: sirve como caso de estudio reproducible (código y mediciones públicas en KataGo-LLM-Team) para estudiar el SFT en dos fases con motor de reglas y etiquetas de KataGo.
- Generación de explicaciones de jugada: el formato de salida, con listado de grupos y comparación de movimientos, puede emplearse para estudiar si las explicaciones ayudan a aprendizaje, aunque la model card indica que nadie ha probado ese efecto.
- Pruebas de robustez de interacción LLM-motor de juego: con un taux de movimientos ilegales del 0 % en las 150 partidas medidas, es adecuado para validar pipelines de integración antes de usar modelos más potentes.
- Evaluación de cuantización Q4_K_M en dominio específico: el archivo GGUF permite comparar la fidelidad del model de 4 bits frente a la versión de precisión completa (48 de 60 movimientos coincidentes en una prueba corta).
- Desarrollo de proxies GTP: el requisito de prompt exacto con la lista de movimientos legales lo convierte en un banco de pruebas útil para implementar y depurar proxies GTP.
- Docencia o divulgación técnica: ejemplo práctico de cómo un modelo de 8B puede aprender un dominio de reglas formales mediante datos etiquetados por motores especializados.

## Benchmarks y rendimiento

Partidas de 50 juegos por oponente, komi 7, una respuesta por jugada, medidas en el modelo de precisión completa:

| Oponente | Resultado |
|---|---|
| Movimientos legales aleatorios | 50 victorias |
| GNU Go 3.8, nivel 1 | 12 victorias, 4 empates, 34 derrotas |
| GNU Go 3.8, nivel 10 | 8 victorias, 1 empate, 41 derrotas |

Métricas adicionales (modelo de precisión completa):

| Métrica | Valor |
|---|---|
| Movimientos ilegales en 150 partidas | 0 |
| Coincidencia con primera elección de KataGo (2.397 posiciones reservadas) | 35,6 % |
| Coincidencia con top-3 de KataGo | 61,1 % |

Prueba corta del archivo GGUF Q4_K_M (60 posiciones):

| Métrica | Valor |
|---|---|
| Jugada legal emitida | 60 de 60 |
| Coincidencia con el modelo de precisión completa | 48 de 60 |
| Primera elección de KataGo | 21 (frente a 23 en precisión completa) |
| Partidas completas sin movimientos ilegales | 4 (2 victorias contra juego aleatorio, 2 derrotas contra GNU Go nivel 1) |

## Requisitos de hardware

- VRAM estimada: el archivo GGUF Q4_K_M ocupa 5,0 GB, por lo que la inferencia cabe en GPUs con 8 GB de VRAM o más, dejando margen para la caché KV. No se ha publicado un desglose de memoria por componente.
- GPUs recomendadas: el despliegue se ha documentado con LM Studio y `llama-server`, lo que permite usar GPUs consumer (por ejemplo, RTX 4090) y profesionales (A100, H100); no hay mediciones específicas por GPU en la información disponible.
- Encaje en GPU de consumo: sí, dado el tamaño del archivo Q4_K_M (5,0 GB) y la ausencia de requisitos de contexto extendido documentados.
- Opciones de despliegue: LM Studio, `llama-server` (llama.cpp) y cualquier runtime compatible con GGUF; la integración con programas de Go se realiza mediante `gtp_proxy_v6`, con instrucciones en DEPLOYMENT.md.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dominio | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3-8B Go v6b (este) | 8,19B | no disponible | Go 9×9 | Apache 2.0 | GGUF |
| Qwen/Qwen3-8B (base) | 8,19B (metadatos del modelo base no verificados aquí) | no disponible | general | Apache 2.0 | safetensors / GGUF |
| Adaptador LoRA v6b (grpo-go-checkpoints) | no disponible | no disponible | Go 9×9 | no disponible | LoRA |

Otras alternativas de la misma categoría (motores de Go basados en redes) no tienen datos comparables publicados en esta información; no disponible.

## Limitaciones y advertencias

- El modelo pierde la mayoría de las partidas contra GNU Go 3.8 (34 derrotas de 50 contra nivel 1 y 41 de 50 contra nivel 10): no es competitivo frente a motores clásicos.
- Pasa aproximadamente la mitad de las veces cuando debería hacerlo.
- No se ha probado si sus explicaciones resultan útiles para un aprendiz.
- No es un modelo conversacional general: exige el prompt exacto que construye el proxy, incluida la lista de movimientos legales; usarlo fuera de ese formato produce resultados no garantizados.
- Solo declara inglés como idioma (en); no hay datos de comportamiento en castellano u otros idiomas.
- La prueba del archivo Q4_K_M se limitó a 60 posiciones y 4 partidas completas, sin bench exhaustivo; la cuantización reduce la coincidencia con KataGo (21 frente a 23 primeras elecciones).
- La longitud de contexto no está documentada; el despliegue debe asumir la ventana por defecto del modelo base sin garantías publicadas para este ajuste.
- Licencia Apache 2.0 permite uso comercial según la licensia del modelo base, pero no se ha evaluado el cumplimiento de condiciones adicionales en el repositorio del autor.

## Enlaces

- Hugging Face: https://huggingface.co/brightonliuzZ/qwen3-8b-go-v6b
- Repositorio del proyecto (código, método y mediciones): https://github.com/BrightonLiu-zZ/KataGo-LLM-Team
- Guía de despliegue: https://github.com/BrightonLiu-zZ/KataGo-LLM-Team/blob/main/docs/DEPLOYMENT.md
- Adaptador LoRA (v6b): https://huggingface.co/brightonliuzZ/grpo-go-checkpoints/tree/main/v6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
