# dendriteholdings/Ingot-XVI-Affine-9B

## Resumen

Ingot-XVI-Affine-9B es un modelo de generacion de texto en formato GGUF publicado por dendriteholdings como espejo publico de una cuantizacion ganadora en Ingot, un subnet de Bittensor en el que los mineros cuantizan un modelo profesor fijo y el validador elige la copia mas cercana a el. El modelo deriva de dendriteholdings/Affine-9B-head mediante cuantizacion y conserva aproximadamente 8.953.803.264 parametros en disco, con un repositorio de 4,1 GB.

Su relevancia no reside en una arquitectura nueva, sino en el procedimiento de evaluacion: el autor mide la divergencia KL por token de respuesta frente al profesor en BF16 y documenta que esta copia obtuvo 0,04946 frente a 0,05120 de la version que vencio en la misma evaluacion. Es, por tanto, un artefacto util para estudiar tecnicas de cuantizacion con criterio de fidelidad distribucional y para reproducir pipelines de cuantizacion competitivos.

No se dispone de datos publicados sobre licencia, idiomas soportados, longitud de contexto ni investigacion asociada; la model card se limita a describir el origen del envio y las instrucciones de ejecucion con un fork especifico de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: dendriteholdings/Affine-9B-head; arquitectura exacta no declarada) |
| Parametros totales | 8.953.803.264 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado (nivel de cuantizacion concreto no declarado; repo de 4,1 GB) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (compatible con el fork de llama.cpp de DendriteLabs) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint dendriteholdings/Affine-9B-head, que actua como profesor fijo en el subnet Ingot de Bittensor. La model card no detalla el numero de capas, dimensiones, mecanismo de atencion ni si el modelo base emplea tecnicas como atencion lineal o decodificacion especulativa; tampoco se documenta el dataset de entrenamiento del profesor, su numero de tokens ni si se aplico RLHF o DPO.

El proceso de produccion es el propio de Ingot: un minero (hotkey `5HTPxjm6PKtSkuYTCXKkrTWn5s8qwsdjHpVGnYKwS283DS86`, uid 80) sube una version cuantizada del profesor y el validador la puntua midiendo la divergencia KL por token de respuesta frente a la distribucion del profesor en BF16, ponderando los dominios por su proporcion de muestras. La copia ganadora de la submission `55a2f2a5-12d3-4959-a9fe-5182fd1bc618` se publica byte a byte, sin retoques, con la misma disposicion y tokenizador que dendriteholdings/Ingot-genesis-Affine-9B-4GB. El resultado declarado es KL 0,04946 frente a 0,05120 de la version anterior.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta de pipeline `text-generation` y la etiqueta `conversational`.
- Inferencia local con llama.cpp, siempre que se use el fork de DendriteLabs en el commit `40e2018`.
- Compatible con endpoints de servidor (`endpoints_compatible`) a traves de `llama-server`.
- Fidelidad distribucional medida frente al profesor, que la hace adecuada como sustituto aproximado del modelo original.
- No se documentan capacidades de vision, audio, tool calling, agentes, razonamiento multi-paso ni multilingues; deben considerarse no verificadas.

## Casos de uso

- Evaluacion de tecnicas de cuantizacion: comparar la divergencia KL de distintos esquemas GGUF frente al profesor BF16 para medir el coste de comprimir un modelo de 9 B a un archivo de 4,1 GB.
- Reproduccion de benchmarks de subnet: reejecutar la evaluacion de Ingot con el commit exacto de llama.cpp para verificar la puntuacion de 0,04946 y auditar la metodologia del validador.
- Servidor de inferencia autocontenido en una unica GPU: desplegar `llama-server` con `-ngl 99 -fa on --jinja` para exponer un endpoint compatible con clientes HTTP en entornos sin acceso a los pesos originales.
- Prototipado conversacional en estacion de trabajo: usar el modelo como aproximacion barata al profesor en pruebas de interfaz o de prompts antes de escalar a la version completa.
- Investigacion sobre consenso en mercados descentralizados: analizar como la metrica KL condiciona el comportamiento de los mineros y si incentiva mejoras reales de cuantizacion.
- Distribucion en entornos con ancho de banda limitado: el repo de 4,1 GB permite mover el modelo en medios fisicos o redes restringidas donde el checkpoint completo no es viable.

## Benchmarks y rendimiento

La model card solo publica la metrica de fidelidad del subnet; no hay resultados de MMLU, HumanEval, GSM8K ni similares.

| Metrica | Ingot-XVI-Affine-9B | Version que vencio en la misma evaluacion |
|---|---|---|
| KL(profesor ‖ modelo) por token de respuesta, ponderada por dominio | 0,04946 | 0,05120 |

Valores mas bajos indican mayor cercania al profesor en BF16 evaluando las mismas respuestas.

## Requisitos de hardware

- Tamano en disco de 4,1 GB, coherente con una cuantizacion de 9 B en torno a 4 bits; la VRAM necesaria para inferencia depende del nivel real de cuantizacion, que no se declara.
- El ejemplo del autor usa `-ngl 99`, es decir, descarga completa de capas en GPU, lo que sugiere que el modelo cabe integro en GPUs de consumo actuales con 8-12 GB de VRAM.
- GPUs recomendadas: no documentadas por el autor. Por tamano, encaja en tarjetas de 8-24 GB; el uso de atencion flash (`-fa on`) acelera la generacion en GPUs Ampere o superiores.
- Opciones de despliegue: exclusivamente el fork de DendriteLabs de llama.cpp en el commit `40e2018`. La model card advierte de que llama.cpp estandar no ejecuta este archivo, por lo que Ollama, vLLM o TGI no estan soportados segun la informacion disponible.
- Compilacion indicada: `cmake -B build -DGGML_CUDA=ON && cmake --build build -j`, y arranque con `build/bin/llama-server -m Ingot-XVI-Affine-9B.gguf -ngl 99 -fa on --jinja`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metrica fidelidad | Licencia | Despliegue |
|---|---|---|---|---|---|
| Ingot-XVI-Affine-9B | 8,953 M | no disponible | KL 0,04946 | no disponible | llama.cpp fork DendriteLabs (commit 40e2018) |
| dendriteholdings/Affine-9B-head (profesor) | no disponible | no disponible | referencia BF16 | no disponible | no disponible |
| dendriteholdings/Ingot-genesis-Affine-9B-4GB | no disponible | no disponible | no disponible | no disponible | llama.cpp fork DendriteLabs (misma disposicion de GGUF) |
| Version vencida en la misma evaluacion de Ingot | no disponible | no disponible | KL 0,05120 | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no declarada: no hay autorizacion explicita para uso comercial ni para redistribucion; debe tratarse como restriccion activa hasta confirmacion del autor.
- No ejecutable con llama.cpp estandar: requiere el fork de DendriteLabs en el commit `40e2018`, lo que complica el mantenimiento y la integracion en infraestructura existente.
- Sin datos de contexto, idiomas ni arquitectura: no es posible planificar tareas con ventana larga ni garantizar cobertura multilingue.
- El modelo es una cuantizacion y hereda el sesgo y el riesgo de alucinacion del profesor dendriteholdings/Affine-9B-head, sin evaluaciones independientes que lo cuantifiquen.
- La evaluacion publicada mide solo fidelidad al profesor en dominios concretos del subnet, no calidad absoluta de las respuestas; un KL bajo no garantiza buen rendimiento en tareas fuera de esa distribucion.
- Los creditos del artefacto corresponden al minero que lo subio; el mantenimiento o soporte del autor original puede no existir.
- Publicado el 26 de diciembre de 2026 con 0 descargas y 0 likes: es un espejo reciente sin validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dendriteholdings/Ingot-XVI-Affine-9B
- Modelo base: https://huggingface.co/dendriteholdings/Affine-9B-head
- Modelo de referencia de formato y tokenizador: https://huggingface.co/dendriteholdings/Ingot-genesis-Affine-9B-4GB
- Fork de llama.cpp: https://github.com/DendriteLabs/llama.cpp
- Commit de evaluacion: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
