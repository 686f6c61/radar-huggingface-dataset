# kussshhhh/qwen3.5-4b-phone-stand-lora

## Resumen

Qwen3.5-4b-phone-stand-lora es un adaptador LoRA (Low-Rank Adaptation) sobre el modelo base Qwen/Qwen3.5-4B, publicado por el usuario kussshhhh en Hugging Face. Su proposito es convertir una peticion breve en lenguaje natural ("una base robusta para videollamadas", "una base baja y ancha para mi iPad") en un diseno de soporte para movil o tableta imprimible en 3D. La salida del modelo es un objeto JSON compacto que describe una polilinea de perfil lateral en milimetros, junto con el grosor de pared, la anchura, el angulo y el estilo. Un programa de geometria independiente se encarga de engrosar esa linea, extruirla y validarla.

El adaptador se entreno mediante ajuste fino por rejection sampling (RFT) contra un verificador determinista de fisica e imprimibilidad, a lo largo de cuatro rondas. No emplea modelo de recompensa ni pasos de gradiente de politica (GRPO/PPO): el verificador unicamente filtra y repara los disenos candidatos. El resultado es un adaptador de aproximadamente 0,2 GB, con rango LoRA 16 y alpha 32, aplicado a todas las proyecciones de atencion y MLP del modelo base.

La relevancia de esta ficha es doble: por un lado, ilustra un caso de uso muy concreto de adaptacion de un LLM pequeno (4B parametros) a un dominio tecnico con verificacion formal; por otro, documenta con datos medidos la mejora obtenida (del 1,4% de disenos validos sin reparacion en el modelo base al 92% en la ronda 4), lo que permite evaluar la eficacia real del pipeline de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3.5-4B |
| Parametros totales | no disponible (adaptador LoRA de ~0,2 GB; el modelo base tiene 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; conversion MLX incluida) |
| Idiomas soportados | no disponible (el prompt de sistema y las salidas estan en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/transformers) y pesos convertidos para MLX en la carpeta `mlx/` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B, un transformer decoder-only de 4.000 millones de parametros del que no se detallan en la informacion disponible ni la composicion del dataset de preentrenamiento ni el numero de tokens. El LoRA tiene rango 16, alpha 32, se aplica a todas las proyecciones de atencion y MLP, y se entreno con learning rate 1e-4, 3 epocas, batch de 8 y precision BF16 sobre una unica GPU H100.

El entrenamiento sigue un esquema de rejection sampling fine-tuning (RFT) en cuatro rondas. En cada ronda se muestrean 8 disenos por prompt con vLLM a temperatura 0,9; cada diseno se compila con un verificador determinista que comprueba que el movil se apoya en el respaldo, que un labio impide que resbale, que el soporte no vuelca bajo un toque de 0,6 N en la parte superior de la pantalla (factor de seguridad 1,25), que el respaldo flexiona 0,5 mm o menos, que las paredes tienen al menos 2,4 mm y que la pieza cabe en una cama de 256 mm. La recompensa combina el exito (1/0), una penalizacion de 0,15 por cada reparacion distinta y una penalizacion de 0,01 por milimetros de desplazamiento medio respecto a la propuesta. Se conserva la mejor muestra por prompt (en la ronda 4, las dos mejores formas distintas), se sustituye por su version reparada, redondeada a 0,5 mm y recompilada hasta que el verificador no requiera reparaciones, y se hace ajuste fino supervisado sobre ese conjunto. No hay modelo de recompensa ni paso de gradiente de politica.

## Capacidades

- Generacion de disenos de soportes para movil y tableta como JSON estructurado con polilinea de perfil lateral, puntos extra, estilo, grosor, anchura, angulo y color.
- Razonamiento geometrico acotado: produce coordenadas en milimetros dentro de los limites x 0..200 e y 0..180, con 3 a 9 puntos por linea principal.
- Cumplimiento de restricciones fisicas aprendidas: angulo de respaldo de 55 a 75 grados, longitud de respaldo de 70 a 120 mm, labio de 10 a 15 mm, pata trasera o apoyo en mesa para evitar el vuelco.
- Salida en formato JSON estricto, adecuada para consumo programatico por un pipeline de geometria.
- Soporte de modo thinking desactivado (la model card indica usar `enable_thinking=False`).
- Capacidades multilingues: no disponibles; el prompt de sistema y las instrucciones estan en ingles.
- Tool calling, function calling, agentes multi-paso, vision y audio: no disponibles o fuera del alcance del adaptador.

## Casos de uso

- Generacion automatica de soportes personalizados en una tienda de impresion 3D: el cliente describe lo que quiere ("una base baja y ancha para mi iPad") y el modelo devuelve el JSON que alimenta el programa de geometria, que engrosa, extruye y valida la pieza antes de enviarla a la impresora.
- Prototipado rapido en estudio de diseno industrial: el disenador itera sobre variantes de perfil lateral (angulo, grosor, estilo geometrico o suave) sin modelar manualmente, y usa el verificador para descartar disenos que no cumplen los criterios de estabilidad.
- Fabricacion bajo demanda con validacion fisica previa: el pipeline verifica apoyo, deslizamiento, vuelco, flexion y grosor minimo antes de imprimir, lo que reduce el numero de piezas fallidas en produccion.
- Educacion en diseno generativo y verificacion formal: el adaptador sirve como ejemplo didactico de RFT con verificador determinista, con metricas medibles por ronda (del 1,4% al 92% de disenos validos sin reparacion).
- Integracion en asistentes de escritorio o aplicaciones de bricolaje digital: un usuario final describe su necesidad y recibe un diseno listo para imprimir, con nombre, color y justificacion de la eleccion de diseno.
- Generacion de catalogos de variantes: a partir de un conjunto de prompts, el modelo produce familias de disenos con estilos y proporciones distintas para poblar un catalogo de productos imprimibles.
- Investigacion en adaptacion de LLM pequenos a dominios con restricciones fisicas: el adaptador y sus datos de entrenamiento permiten reproducir el pipeline de RFT y comparar con el modelo base.

## Benchmarks y rendimiento

Resultados sobre 24 prompts reservados, 3 muestras por prompt a temperatura 0,7, evaluados por el mismo verificador:

| Modelo | Funciona sin reparacion | Reparaciones por diseno | Pasa tras reparacion | Recompensa |
|---|---|---|---|---|
| Qwen3.5-4B base | 1,4% | 1,99 | 68% | 0,33 |
| Ronda 1 | 32% | 1,45 | 79% | 0,46 |
| Ronda 2 | 56% | 0,59 | 81% | 0,57 |
| Ronda 3 | 86% | 0,19 | 96% | 0,90 |
| Ronda 4 (este adaptador) | 92% | 0,13 | 100% | 0,95 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa unos 0,2 GB; el modelo base de 4B requiere aproximadamente 8 GB en BF16 y alrededor de 3-4 GB en cuantizacion de 4 bits (estimacion orientativa, no confirmada en la informacion disponible).
- GPU recomendadas: el entrenamiento se hizo en 1x H100; para inferencia basta una GPU consumer moderna con al menos 8 GB de VRAM en BF16.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4070, RTX 4080, RTX 4090, y en Apple Silicon mediante la conversion MLX incluida.
- Opciones de despliegue: vLLM (usado en el muestreo del entrenamiento), transformers + PEFT, y `mlx_lm.server` con `--adapter-path mlx/` en Apple silicon. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4b-phone-stand-lora | 4B (base) + LoRA r=16 | no disponible | LoRA especializado en diseno de soportes 3D | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | Modelo generalista de texto | no disponible | Hugging Face |
| Adaptadores LoRA de dominio publico | variable | variable | Ajuste fino supervisado generico | variable | Hugging Face |

No se dispone de informacion sobre otros adaptadores especializados en diseno CAD o imprimibilidad 3D con los que comparar directamente; la comparacion mas significativa es contra el modelo base, cuyos resultados se recogen en la tabla de benchmarks.

## Limitaciones y advertencias

- El adaptador solo genera soportes para movil y tableta a partir de un unico perfil lateral extruido; no cubre otros tipos de pieza.
- Los disenos estan pensados para pasar por el verificador antes de imprimir: el 8% de las muestras de la ronda 4 todavia requieren alguna reparacion.
- La fisica del verificador es simplificada: deslizamiento sin friccion, vuelco de cuerpo rigido, rigidez por formula de viga y PLA nominal. Ningun diseno ha sido validado con una impresion fisica real.
- La variedad de disenos se redujo durante el entrenamiento: unas 42 formas distintas por cada 72 muestras, frente a 63 del modelo base.
- El modelo a veces duplica una linea sobre si misma para formar el labio, en contra de sus instrucciones, lo que puede producir geometrias invalidas.
- Riesgo de alucinacion en las coordenadas y en la justificacion del diseno (`why`); conviene validar siempre la salida con el verificador.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia apache-2.0 en el adaptador; deben verificarse las condiciones del modelo base Qwen3.5-4B para uso comercial.
- El prompt de sistema y las instrucciones estan en ingles; el rendimiento en castellano no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/kussshhhh/qwen3.5-4b-phone-stand-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
