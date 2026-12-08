# Abhay-Anand-04/unet-steer-math-vae-qwen3-1.7b-epoch4

## Resumen

`unet-steer-math-vae-qwen3-1.7b-epoch4` es un adaptador VAE (autoencoder variacional) publicado por Abhay-Anand-04 que opera sobre las secuencias de estados ocultos de `Qwen/Qwen3-1.7B-Base`. No es un modelo de generacion de texto autonomo: es un checkpoint congelado que reconstruye el estado oculto final del LLM a partir de una ventana causal de nueve posiciones, pensado para los experimentos de comparacion con GRPO del proyecto Unet-Steer en tareas de matematicas.

El artefacto tiene 37.761.536 parametros en FP32 (unos 144 MiB en safetensors), una dimension oculta de 2.048, un espacio latente de 1.536 y una posterior gaussiana diagonal puntual con normalizacion RMS por token. Se entreno desde cero sobre 56.000 trayectorias de matemticas (ocho por cada una de 7.000 preguntas) procedentes del split MATH del propio autor.

Su relevancia es metodologica mas que de producto: sirve como pieza reproducible para estudiar la reconstruccion de estados ocultos y como inicializacion para nuevos ajustes, con metricas de validacion publicadas (95,18 % de acuerdo de token en modo media sobre 116.303 posiciones retenidas). El repo tiene 0 descargas y 0 likes en el momento de la consulta, y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE causal de profundidad cero sobre estados ocultos (ventana causal de 9 posiciones, posterior gaussiana diagonal puntual, normalizacion RMS por token) |
| Parametros totales | 37.761.536 (FP32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana causal de 9 posiciones sobre secuencias de estados ocultos del LLM base |
| Tipos de cuantizacion | no disponible (export solo en FP32 safetensors) |
| Idiomas soportados | en |
| Licencia | MIT (pesos VAE); el modelo base Qwen3-1.7B-Base conserva Apache-2.0 |
| Formato de pesos | safetensors (`vae.safetensors`, ~144 MiB) + `config.json` + `manifest.json` |
| Dimension oculta (entrada) | 2.048 |
| Ancho latente | 1.536 |
| Modelo base requerido | `Qwen/Qwen3-1.7B-Base`, revision `ea980cb0a6c2ae4b936e82123acc929f1cec04c1` |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

El adaptador es un VAE de profundidad cero que toma secuencias de estados ocultos del LLM congelado y las reconstruye mediante una ventana causal de nueve posiciones, normalizacion RMS por token y una posterior gaussiana diagonal puntual. En modo media se usa z = mu; en modo muestreado, z = mu + s·sigma·epsilon. La salida del decoder es el estado oculto final reconstruido, que se pasa a la cabeza de salida del LLM (congelada o emparejada) para producir la distribucion de siguiente token.

El entrenamiento parte del split MATH del autor y de sus rollouts: 56.000 trayectorias (ocho por pregunta sobre 7.000 preguntas), con 41.991.019 posiciones de prediccion por epoca. Se uso AdamW con LR 0,0002, weight decay 0,01, recorte de norma de gradiente en 1 y un presupuesto efectivo de 67.783 posiciones de prediccion por lote, con calculo del profesor en BF16 y VAE en FP32. La funcion de perdida combina KL forward desde la distribucion del profesor hacia la reconstruida mas beta veces la KL de la posterior a N(0,I), con beta calentado linealmente hasta 0,001 en cinco epocas; la epoca 4 usa beta = 0,0008. Este export corresponde a la epoca 4 (2.500 actualizaciones), seleccionada explicitamente para la campana GRPO en curso, no como mejor epoca sobre el entrenamiento posterior.

## Capacidades

- Reconstruccion de estados ocultos del LLM base a partir de ventanas causales de nueve posiciones.
- Inferencia congelada en modo media (z = mu) y modo muestreado (z = mu + s·sigma·epsilon).
- Inicializacion de nuevos ajustes finos del VAE sobre el mismo LLM emparejado.
- Soporte para experimentos GRPO sobre la representacion reconstruida.
- No genera texto de forma autonoma: requiere cargarse junto a `Qwen/Qwen3-1.7B-Base` y su cabeza de salida.
- Sin soporte de tool calling, agentes, vision, audio ni modo de razonamiento explicito (no aplica a este artefacto).
- Cobertura linguistica limitada al ingles segun la model card.

## Casos de uso

- Investigacion en representaciones internas: cargar el VAE con `unet_steer.models.shallow_vae.load_shallow_vae` y analizar como se comprime y reconstruye el estado oculto final de Qwen3-1.7B-Base en tareas de matemticas.
- Reproducibilidad de experimentos GRPO: usar el checkpoint congelado de la epoca 4 como referencia fija en comparaciones de Unet-Steer, ya que el autor lo selecciono explicitamente para esa campana.
- Inicializacion de nuevos ajustes del VAE: partir de estos pesos para entrenar un VAE adaptado a otro dominio o a otra revision del LLM base, siguiendo la guia de recoleccion de rollouts del repositorio de codigo.
- Estudio de calibracion de la posterior: comparar el modo media y el modo muestreado (con su parametro s) para medir el impacto del muestreo en el acuerdo de token y la KL forward.
- Auditoria de exportacion: verificar la igualdad tensor a tensor con el checkpoint original usando `manifest.json` y los checksums embebidos en los metadatos de safetensors.
- Docencia y divulgacion: ejemplo compacto (37,7 M de parametros, 144 MiB) de VAE sobre estados ocultos para explicar tecnicas de reconstruccion y KL en modelos de lenguaje.

## Benchmarks y rendimiento

| Metrica | Modo media | Modo muestreado |
|---|---|---|
| Posiciones de prediccion retenidas | 116.303 | 116.303 |
| Acuerdo de token con el argmax del profesor | 95,1781 % | 95,1506 % |
| KL forward | 0,0346175 | 0,0350175 |

El acuerdo mide la reconstruccion del argmax del profesor, no la correccion de la respuesta matematica ni una mejora sobre el LLM. No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM para el VAE: aproximadamente 144 MiB en FP32, marginal frente al modelo base.
- El coste real lo domina `Qwen/Qwen3-1.7B-Base` en BF16/FP16 (unos 3,4 GB de pesos) mas cache KV y activaciones.
- GPU recomendadas: cualquier GPU con al menos 8 GB para el conjunto LLM + VAE en precision reducida; A100/H100 para entrenamiento o GRPO a mayor escala.
- Cabe en GPU de consumo: RTX 3060 12 GB, RTX 4070, RTX 4090, entre otras, siempre que se disponga de memoria suficiente para el LLM base.
- Despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI de forma directa, ya que requiere el codigo de Unet-Steer (`unet_steer.models.shallow_vae.load_shallow_vae`) y el LLM emparejado en la revision exacta indicada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| unet-steer-math-vae-qwen3-1.7b-epoch4 | VAE sobre estados ocultos | 37,7 M (FP32) | ventana causal de 9 posiciones | MIT | Hugging Face, requiere codigo Unet-Steer |
| Qwen/Qwen3-1.7B-Base | LLM transformer | 1,7 B | no disponible en la informacion | Apache-2.0 | Hugging Face |
| SAE / probes sobre estados ocultos (alternativas genericas) | Herramientas de interpretabilidad | variable | no aplica | variable | no disponible |

No se dispone de datos de benchmarks comparables entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de generacion de texto: usarlo de forma aislada no produce respuestas; necesita el LLM base y la cabeza de salida.
- Solo funciona con `Qwen/Qwen3-1.7B-Base` en la revision `ea980cb0a6c2ae4b936e82123acc929f1cec04c1`; otras revisiones pueden invalidar la reconstruccion.
- Entrenado exclusivamente sobre datos de matematicas en ingles; el rendimiento fuera de ese dominio no esta caracterizado.
- El acuerdo del 95,18 % mide reconstruccion del argmax del profesor, no correccion matematica; no debe interpretarse como mejora del LLM.
- La epoca 4 se eligio para una campana GRPO concreta, no por ser la mejor sobre el entrenamiento posterior.
- El export no permite reanudar exactamente el estado del optimizador del VAE original; solo inferencia congelada, GRPO o inicializacion de nuevos ajustes.
- Riesgo de sesgos y alucinacion: no evaluado en la informacion disponible; heredaria en ultima instancia los del LLM base.
- Uso comercial permitido por MIT en los pesos del VAE, pero el modelo base Qwen3-1.7B-Base conserva Apache-2.0 y los datos MATH su atribucion MIT, que deben respetarse por separado.
- Repo con 0 descargas y 0 likes: sin validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Abhay-Anand-04/unet-steer-math-vae-qwen3-1.7b-epoch4
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/Abhay-Anand-04/unet-steer-math-qwen3-1.7b
- Codigo Unet-Steer (rama `codex/shareable-vae-package`): https://github.com/AbhayAnandUCSD/Unet-Steer/tree/codex/shareable-vae-package
- Repositorio principal Unet-Steer: https://github.com/AbhayAnandUCSD/Unet-Steer
