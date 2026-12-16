# dendriteholdings/Ingot-V-Affine-9B

## Resumen

Ingot-V-Affine-9B es un modelo de generacion de texto en formato GGUF publicado por dendriteholdings como espejo publico de una submission ganadora en Ingot, un subnet de Bittensor en el que los mineros cuantizan un modelo profesor fijo y el validador premia la copia que mas se aproxima a el. El modelo deriva de dendriteholdings/Affine-9B-head y cuenta con 8.953.803.264 parametros (aproximadamente 9B), con un repositorio de 6,0 GB.

Su relevancia es doble: por un lado, documenta un caso real de cuantizacion competitiva evaluada por divergencia KL frente al profesor en BF16 (KL de 0,01586 en su evaluacion ganadora, frente a 0,03018 del "king" al que supero); por otro, exige un fork especifico de llama.cpp (DendriteLabs/llama.cpp en el commit 40e2018) porque el layout y el tokenizador no son compatibles con llama.cpp estandar. No se dispone de informacion sobre licencia, idiomas soportados ni arquitectura interna mas alla de lo indicado en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: dendriteholdings/Affine-9B-head) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizacion concreta no especificada; repo de 6,0 GB) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (layout y tokenizador de Ingot-genesis-Affine-9B-6GB) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna (tipo de transformer, atencion, capas) ni sobre el proceso de entrenamiento del modelo base Affine-9B-head. Lo que si se documenta es el proceso de cuantizacion: el modelo es la subida literal de un minero (hotkey 5GroCEbTKS1LWeX3TYLGKtjzBSZu9AkkgmqYD2YU9EbLGmSE, uid 136) de la submission 0b3e7ff9-679e-4d47-9991-ce4af8aa5309, coronada en el subnet Ingot de Bittensor.

La innovacion tecnica destacable es el criterio de evaluacion: se mide la divergencia KL entre las distribuciones de siguiente token del profesor en BF16 y las del modelo cuantizado, por token de respuesta y ponderando los dominios por su cuota de muestras. El modelo ganador obtuvo KL 0,01586 frente a 0,03018 del rey anterior en la misma evaluacion. El resultado es un GGUF con el layout y tokenizador de Ingot-genesis-Affine-9B-6GB pero con pesos propios del minero.

## Capacidades

- Generacion de texto conversacional (pipeline_tag: text-generation, tag conversational).
- Cuantizacion fiel al profesor: el objetivo de entrenamiento/seleccion es preservar las distribuciones del modelo base en BF16.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Ejecucion mediante llama-server del fork de DendriteLabs de llama.cpp con flags -ngl 99 -fa on --jinja.
- No se documentan capacidades de tool calling, agentes, vision, audio, modo de razonamiento ni multilingues.

## Casos de uso

- Inferencia local de un modelo de ~9B en formato GGUF: el peso de 6,0 GB permite cargar el modelo en GPUs de consumo con cuantizacion agresiva y servir generacion de texto conversacional mediante llama-server.
- Evaluacion de tecnicas de cuantizacion: sirve como referencia publica de una cuantizacion ganadora en un subnet competitivo, util para comparar metodos propios midiendo KL frente al profesor BF16.
- Reproduccion de pipelines de Bittensor/Ingot: permite reproducir la evaluacion del subnet con el mismo commit de llama.cpp (40e2018) y el mismo layout de tokenizador.
- Servicio de chat autohospedado: con --jinja activado, el servidor expone una API compatible con endpoints para integrar el modelo en aplicaciones conversacionales internas.
- Investigacion sobre fidelidad de cuantizacion: el par (profesor BF16, cuantizado con KL 0,01586) permite estudiar la relacion entre tamano de cuantizacion y divergencia de distribuciones por dominio.
- Despliegue en entornos con llama.cpp personalizado: equipos que ya usan el fork de DendriteLabs pueden incorporar el modelo sin cambios de infraestructura, reutilizando el mismo binario y flags.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de rendimiento es la divergencia KL frente al profesor:

| Metrica | Este modelo | Rey anterior (misma eval) |
|---|---|---|
| KL(profesor BF16 ‖ modelo) por token de respuesta | 0,01586 | 0,03018 |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 6,0 GB, por lo que la inferencia completa requiere al menos ~6-7 GB de VRAM; con offload parcial a CPU puede ejecutarse con menos.
- GPU recomendadas: no hay datos especificos; por tamano, cabe en RTX 3060 12 GB, RTX 4070, RTX 4090 y GPUs de datacenter (A100, H100) con holgura.
- Cabe en GPU de consumo: si, en cualquier GPU con 8 GB o mas de VRAM usando el GGUF completo, o menos con offload.
- Opciones de despliegue: exclusivamente el fork DendriteLabs/llama.cpp en el commit 40e2018879d328e41cb0695ecaa862755172612c (build con -DGGML_CUDA=ON); llama.cpp estandar no lo ejecuta. Comando de ejemplo: `build/bin/llama-server -m Ingot-V-Affine-9B.gguf -ngl 99 -fa on --jinja`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-V-Affine-9B | ~9B | no disponible | KL 0,01586 vs profesor | no disponible | GGUF en HF, requiere fork de llama.cpp |
| Ingot-genesis-Affine-9B-6GB | no disponible (~6 GB GGUF) | no disponible | no disponible | no disponible | GGUF en HF, mismo layout/tokenizador |
| dendriteholdings/Affine-9B-head | ~9B (modelo base) | no disponible | no disponible | no disponible | HF (modelo base) |

No se dispone de datos suficientes para comparar con modelos de la misma categoria fuera de la familia Affine/Ingot.

## Limitaciones y advertencias

- Licencia no disponible: no puede asumirse uso comercial permitido; hay que contactar con el autor antes de produccion.
- Idiomas no declarados: no hay garantia de cobertura multilingue.
- Longitud de contexto no documentada: no se puede planificar para tareas de contexto largo.
- Requiere un fork no estandar de llama.cpp (DendriteLabs, commit 40e2018): no funciona con llama.cpp oficial, Ollama ni vLLM sin adaptacion.
- Riesgo de alucinacion inherente a los modelos de ~9B; no hay evaluaciones publicadas de calidad fuera de la metrica KL.
- Es un espejo de una submission de minero: el credito y la responsabilidad del contenido de los pesos son del minero; no hay garantia de auditoria del proceso de cuantizacion.
- Cero descargas y cero likes en el momento de la ficha: no hay evidencia comunitaria de uso en produccion.
- La metrica KL mide fidelidad al profesor, no calidad absoluta: un modelo muy fiel a un profesor mediocre hereda sus limitaciones.

## Enlaces

- Hugging Face: https://huggingface.co/dendriteholdings/Ingot-V-Affine-9B
- Modelo base: https://huggingface.co/dendriteholdings/Affine-9B-head
- Modelo de referencia de layout/tokenizador: https://huggingface.co/dendriteholdings/Ingot-genesis-Affine-9B-6GB
- Fork de llama.cpp: https://github.com/DendriteLabs/llama.cpp
- Commit de evaluacion: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
