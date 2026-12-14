# AlienHu/nav2-natural27

## Resumen

NAV2 Natural27 es un adaptador de navegación visual-lenguaje construido sobre el modelo base Qwen/Qwen3.5-4B. Lo desarrolla el usuario AlienHu y se publica bajo el identificador AlienHu/nav2-natural27. El modelo resuelve una tarea muy concreta: dada una imagen RGB frontal, una instrucción en inglés y hasta 16 acciones expertas recientes, predice puntuaciones de calor (heat scores) para 27 puntos finales discretos y cuatro tokens de acción por cada punto final.

Se trata de un ajuste fino con adaptadores LoRA de lenguaje (rango 8, alpha 16) más una cabeza de navegación y una proyección de entrada, entrenado sobre 648.572 fotogramas y 30.752 episodios en inglés de los conjuntos R2R y RxR. El repositorio ocupa 4,1 GB e incluye dos checkpoints (resume-0.pt en el paso 800 y resume-1.pt en el paso 988, este último el seleccionado por latest.json).

Su relevancia es acotada: es un artefacto de investigación para navegación visual-lenguaje en robótica (integrado con Nav2), no un modelo de propósito general. No se ha evaluado su rendimiento en navegación en bucle cerrado y no se seleccionó ningún checkpoint por rendimiento en validación, por lo que debe tratarse como material experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3.5-4B + cabeza de navegación y proyección de entrada |
| Parametros totales | No disponible (el repo pesa 4,1 GB e incluye checkpoints con estado del optimizador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | PyTorch (.pt): resume-0.pt y resume-1.pt |
| Modelo base | Qwen/Qwen3.5-4B (revision 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a) |
| LoRA | Rango 8, alpha 16 (solo adaptadores de lenguaje) |
| Salidas | Heat scores [batch, 27] y acciones [batch, 27, 4, 4]; clases F, L, R, S |
| Rejilla guardada | Forma (27, 2) |
| Entorno | Python 3.12, PyTorch 2.6.0+cu124, transformers 5.20.2, fla-core 0.4.0, einops 0.8.1, causal-conv1d 1.5.0.post8 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B y le añade adaptadores LoRA de lenguaje (rango 8, alpha 16) junto con una cabeza de navegación específica y una proyección de entrada que transforma la imagen RGB frontal y la instrucción en inglés en representaciones utilizables. No incorpora módulo de memoria. Cada checkpoint guarda los adaptadores LoRA, la cabeza de navegación, la proyección de entrada, el estado del optimizador y metadatos de entrenamiento; cargarlo requiere el modelo base Qwen3.5-4B y el código Natural27 correspondiente.

El entrenamiento se realizó en una única pasada sobre 648.572 fotogramas y 30.752 episodios en inglés de R2R y RxR, con 988 actualizaciones y tamaños de lote efectivos publicados de 1024 / 512 / 512 / 256. Se usaron cuatro GPU RTX 5880 Ada. Los datos provienen del dataset WaltzZ105/nav2-expert-chunk4-20261211 (revision 9c80e5b25ff947c2c5d045b9e9c85a4468c07a37), con la release de etiquetas Natural27 expert_natural27_20261213 y manifest SHA256 25d14e8d85e0f95209485f49094bc363e93aa620ddfaecc7d0ab43f18a8cebad. No se menciona RLHF ni DPO; el entrenamiento es supervisado sobre acciones expertas.

## Capacidades

- Predicción de heat scores para 27 puntos finales discretos de navegación a partir de una imagen RGB frontal.
- Predicción de cuatro tokens de acción por punto final, con clases F (avanzar), L (izquierda), R (derecha) y S (parar).
- Condicionamiento por instrucción en lenguaje natural en inglés.
- Uso de hasta 16 acciones expertas recientes como contexto de entrada.
- Integración prevista con Nav2 para navegación visual-lenguaje.
- No dispone de tool calling ni function calling documentados.
- No dispone de capacidades de agente o razonamiento multi-paso documentadas.
- Capacidades multilingües limitadas al inglés.
- No se documentan modos especiales (thinking, visión general, audio) más allá de la entrada de imagen frontal.

## Casos de uso

- Navegación visual-lenguaje en interiores: el modelo recibe una imagen frontal y una instrucción en inglés y produce puntuaciones sobre 27 puntos finales, lo que permite seleccionar el siguiente objetivo de navegación en un robot equipado con Nav2.
- Investigación en seguimiento de instrucciones para robótica: sirve como base para experimentos que estudien cómo un modelo de lenguaje visual traduce instrucciones en acciones discretas de movimiento.
- Reentrenamiento y ablaciones: al incluir estado del optimizador y metadatos, los checkpoints permiten reanudar el entrenamiento o comparar configuraciones (por ejemplo, sin módulo de memoria) en un entorno controlado.
- Evaluación de etiquetado Natural27: útil para validar la release de etiquetas expert_natural27_20261213 frente a fotogramas concretos, como el ejemplo documentado en R2R/train/5186.
- Prototipado de políticas de parada: la clase S permite estudiar cuándo el modelo decide detener la navegación en función del contexto de acciones recientes.
- Reproducción de experimentos: con el código en el commit 803a949 y las dependencias fijadas, se puede reproducir la pasada de entrenamiento publicada en hardware comparable (cuatro RTX 5880 Ada).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente documenta una comprobación de inferencia sobre tres fotogramas de entrenamiento con salidas finitas; en el fotograma terminal R2R/train/5186, paso 104, el punto final de mayor puntuación predijo FFFF y no predijo STOP. El rendimiento en navegación en bucle cerrado no ha sido evaluado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio pesa 4,1 GB e incluye estado del optimizador, por lo que el peso del adaptador es menor que esa cifra; la inferencia requiere además cargar el modelo base Qwen3.5-4B.
- GPU recomendadas: no disponibles. El entrenamiento se realizó con cuatro RTX 5880 Ada.
- Cabe en GPU de consumo: probablemente sí para inferencia del adaptador, pero no se documenta; requiere verificar la carga del modelo base de 4B.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; la carga requiere el código Natural27 correspondiente y PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AlienHu/nav2-natural27 | No disponible (base 4B) | No disponible | Navegación visual-lenguaje (27 puntos finales) | No disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B | 4B (aprox.) | No disponible | Modelo de lenguaje general | No disponible | Hugging Face |
| Alternativas de navegación visual-lenguaje | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros modelos comparables de navegación visual-lenguaje en la documentación proporcionada.

## Limitaciones y advertencias

- No se evaluó el rendimiento en navegación en bucle cerrado; solo se comprobó inferencia en tres fotogramas de entrenamiento.
- Ningún checkpoint fue seleccionado por rendimiento en validación; se eligió el más reciente (resume-1.pt, paso 988).
- Solo soporta inglés.
- No se especifica licencia, lo que impide confirmar condiciones de uso comercial.
- El modelo está especializado en una tarea muy concreta y no debe usarse como modelo de lenguaje general.
- Riesgo de sobreajuste a los datos de entrenamiento (R2R y RxR) y a la release de etiquetas Natural27.
- Requiere el modelo base Qwen3.5-4B y el código Natural27 en el commit indicado para cargarse correctamente.
- No se documentan sesgos conocidos ni tasas de alucinación.
- El repositorio incluye estado del optimizador, lo que aumenta el tamaño y no es necesario para inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlienHu/nav2-natural27
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Código Natural27 (commit 803a949): https://github.com/WaltzZ105/nav2-natural27/tree/803a949e7b930d143e8aa5628b7659ab316a4d82
- Dataset de entrenamiento: https://huggingface.co/datasets/WaltzZ105/nav2-expert-chunk4-20261211/tree/9c80e5b25ff947c2c5d045b9e9c85a4468c07a37
