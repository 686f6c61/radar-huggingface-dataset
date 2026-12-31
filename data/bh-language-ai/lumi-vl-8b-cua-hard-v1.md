# BH-Language-AI/lumi-vl-8b-cua-hard-v1

## Resumen

lumi-vl-8b-cua-hard-v1 es un adaptador LoRA de PEFT sobre el modelo base Qwen/Qwen3.5-9B, desarrollado por BH-Language-AI, orientado a grounding de elementos de interfaz grafica (GUI grounding) en tareas de computer use (CUA). El adaptador se ha entrenado especificamente sobre un subconjunto minado de iconos dificiles de GroundCUA (elementos pequenos, barras de herramientas densas, interfaces CAD, audio e IDE) para mejorar la localizacion precisa de iconos que los modelos generalistas suelen fallar.

El modelo resuelve el problema de identificar y devolver coordenadas de clic sobre elementos visuales en capturas de pantalla, mediante un prompt de tool calling que invoca la funcion `computer_use` con coordenadas normalizadas 0-1000. Sobre ScreenSpot-Pro completo (1.581 items) alcanza un 71,16 % de acierto con estrategia zoom=pred, frente al 67,30 % del modelo base lumi-vl-8b-cua, con una mejora de +6,13 puntos porcentuales en el subconjunto de iconos.

Es relevante porque el repo contiene unicamente los pesos del adaptador LoRA (0,5 GB), no un modelo fusionado ni GGUF, y requiere el modelo base Qwen/Qwen3.5-9B para su despliegue. La licencia es Apache 2.0 y los idiomas declarados son bosnio, croata, serbio e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (base Qwen/Qwen3.5-9B) con adaptador LoRA PEFT |
| Parametros totales | No disponible (adaptador LoRA r=64, alpha=128; tamano del repo 0,5 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo pesos LoRA en safetensors; no hay GGUF) |
| Idiomas soportados | bs, hr, sr, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-9B, un modelo vision-language de tipo image-text-to-text. La configuracion LoRA usa r=64, alpha=128, dropout 0,05 y modulos objetivo `.*(q_proj|k_proj|v_proj|o_proj|gate_proj|up_proj|down_proj)$`, inicializado a partir del adaptador previo BH-Language-AI/lumi-vl-8b-cua. El entrenamiento se realizo en LUMI MI250X (8 GCD por nodo, solo particiones GPU), 480 pasos, batch efectivo 8, BF16 y learning rate 1e-6.

Los datos provienen de un minado hard-icon de GroundCUA: 385.785 elementos pequenos unicos (lado minimo del bbox <=32 px o area <=0,0005·W·H) multiplicados por 2, mas 8.824 filas de replay normal, totalizando 780.394 filas sobre 75 aplicaciones. Las capturas son de 2 MP, con aumento por recorte (p=0,5) y recorte del 15-35 % alrededor del objetivo redimensionado al origen. La innovacion tecnica principal es el enfoque de minado y aumento orientado a iconos dificiles, junto con la estrategia de evaluacion zoom=pred (prediccion inicial, recorte del 50 % alrededor, reescalado y segunda prediccion con mapeo de coordenadas).

## Capacidades

- Grounding de elementos GUI: devuelve coordenadas normalizadas 0-1000 para clic izquierdo mediante tool calling con la funcion `computer_use`.
- Soporte de tool calling con formato XML `<tool_call>` y parser oficial de ScreenSpot-Pro.
- Razonamiento visual sobre capturas de pantalla de 2 MP (hasta 2-4K con `max_pixels` ampliado).
- Capacidades multilingues declaradas: bosnio, croata, serbio e ingles.
- Capacidad de computer use en un solo paso (left_click) con estrategia opcional de zoom en dos pasadas.
- No dispone de modo thinking activado en el ejemplo de uso (se invoca con `enable_thinking=False`).

## Casos de uso

- Automatizacion de escritorio: el modelo identifica iconos y controles en capturas de 2 MP y devuelve coordenadas para que un agente ejecute clics, adecuado para tareas repetitivas en aplicaciones de escritorio.
- Grounding en interfaces CAD, audio e IDE: el entrenamiento especifico en barras de herramientas densas lo hace apto para localizar botones pequenos en entornos tecnicos donde los modelos generalistas fallan.
- Agentes computer use multi-paso: integrado en un bucle de captura-prediccion-clic, con la estrategia zoom=pred para mejorar la precision en elementos de menos de 32 px.
- Evaluacion de pipelines de GUI grounding: el repo incluye predicciones por item y el harness `eval_official.py`, util para reproducir y comparar resultados en ScreenSpot-Pro.
- Investigacion en adaptadores LoRA para vision-language: sirve como referencia de minado hard-icon y aumento por recorte sobre Qwen3.5-9B.
- Automatizacion de pruebas de interfaz: localizar controles por descripcion textual en capturas para generar acciones de prueba en aplicaciones de escritorio.

## Benchmarks y rendimiento

ScreenSpot-Pro completo (1.581 items: 977 texto + 604 icono), zoom=pred, decodificacion greedy, point-in-bbox inclusivo:

| Modelo | Overall | Texto | Icono |
|---|---:|---:|---:|
| lumi-vl-8b-cua-hard-v1 (adaptador, prompt tool-call oficial) | 1125/1581 = 71,16 % | 786/977 = 80,45 % | 339/604 = 56,13 % |
| lumi-vl-8b-cua base (prompt tap-JSON nativo) | 1064/1581 = 67,30 % | 762/977 = 77,99 % | 302/604 = 50,00 % |
| Delta | +3,86 pp | +2,46 pp | +6,13 pp |

Sin zoom (single-shot):

| Modelo | Overall | Texto | Icono |
|---|---:|---:|---:|
| Adaptador hard (prompt oficial, nozoom) | 1017/1581 = 64,33 % | 738/977 = 75,54 % | 279/604 = 46,19 % |
| Base tap (nozoom) | 1023/1581 = 64,71 % | 742/977 = 75,95 % | 281/604 = 46,52 % |

En el subconjunto de 604 iconos: adaptador hard 339/604 = 56,13 % frente a base tap 307/604 = 50,83 % (+5,30 pp).

Caveat de protocolo: el adaptador hard se entreno y evaluo con el prompt/parser oficial de tool call de ScreenSpot-Pro, mientras que lumi-vl-8b-cua se evaluo con su prompt tap-JSON nativo. La ganancia se observa solo con zoom=pred; en single-shot nozoom el adaptador queda ligeramente por debajo del base (64,33 % frente a 64,71 %). Es una evaluacion interna, no un resultado de leaderboard de terceros. El flagship 27B cua (v39: 72,74 % nozoom, 78,56 % zoom; icono 63,9 %) sigue siendo superior.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al cargar Qwen/Qwen3.5-9B en BF16 mas el adaptador LoRA (0,5 GB), se requiere aproximadamente el espacio del modelo base mas el adaptador.
- GPU recomendadas: el entrenamiento se realizo en LUMI MI250X (AMD Instinct); para inferencia se asume GPU con suficiente memoria para un modelo de 9B en BF16, aunque no se especifican modelos concretos.
- Cabe en GPU consumer: no disponible (no se indica).
- Opciones de despliegue: transformers con `AutoProcessor`, `AutoModelForImageTextToText` y `PeftModel`; no hay GGUF ni pesos fusionados, por lo que llama.cpp y Ollama no son aplicables directamente.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ScreenSpot-Pro (zoom) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lumi-vl-8b-cua-hard-v1 | Adaptador LoRA sobre 9B | No disponible | 71,16 % overall / 56,13 % icono | Apache 2.0 | Hugging Face (solo adaptador) |
| lumi-vl-8b-cua (base) | Adaptador LoRA sobre 9B | No disponible | 67,30 % overall / 50,00 % icono | Apache 2.0 | Hugging Face |
| cua 27B flagship (v39) | 27B | No disponible | 78,56 % zoom / 63,9 % icono | No disponible | No disponible en la informacion |

## Limitaciones y advertencias

- Solo contiene pesos LoRA: no hay modelo fusionado ni GGUF; es obligatorio cargar Qwen/Qwen3.5-9B y el adaptador con PEFT.
- La mejora sobre el base se limita a zoom=pred; en single-shot nozoom el rendimiento es ligeramente inferior (64,33 % frente a 64,71 %).
- La comparacion con el base usa prompts distintos (tool-call oficial frente a tap-JSON nativo), lo que introduce un caveat de protocolo en la evaluacion.
- Evaluacion interna, no verificada por terceros ni en leaderboard oficial.
- Restriccion de accion: el prompt de ejemplo solo permite `left_click`, sin otras acciones de raton o teclado.
- Idiomas declarados limitados a bs, hr, sr y en; no se declara espanol.
- Riesgo de alucinacion de coordenadas cuando el elemento no esta presente o es ambiguo; el prompt indica "guess a most likely one" si no hay certeza.
- No se especifican sesgos conocidos ni limitaciones de contexto en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua-hard-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Adaptador base: https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua
- Repositorio de evaluacion (referenciado): BH-Language-AI/cua (harness `eval_official.py`)
