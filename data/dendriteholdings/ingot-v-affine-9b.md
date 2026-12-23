# dendriteholdings/Ingot-V-Affine-9B

## Resumen

Ingot-V-Affine-9B es un modelo de generacion de texto en formato GGUF, publicado por dendriteholdings como espejo publico de una sumision ganadora en Ingot, un subnet de Bittensor en el que los mineros cuantizan un modelo profesor fijo y el validador premia la copia que mas se aproxima a el. El modelo deriva de dendriteholdings/Affine-9B-head y conserva los pesos del minero ganador (hotkey `5CRwnApx8GLazJ9suqWzYqXJP4pawCkjFRntnFQzerbsFrk5`, uid 94) sin modificaciones.

Su relevancia es doble: por un lado, documenta un caso real de cuantizacion competitiva evaluada con divergencia KL frente al profesor en BF16 (0,08667 frente a 0,10202 del modelo que gano en la misma evaluacion); por otro, sirve como referencia practica de un GGUF que no funciona con llama.cpp estandar y requiere un fork especifico. El repositorio ocupa 4,1 GB y el modelo declara 8.953.803.264 parametros en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo derivado de Affine-9B-head; no se detalla en la informacion proporcionada) |
| Parametros totales | 8.953.803.264 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (nivel de cuantizacion concreto no disponible) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (archivo `Ingot-V-Affine-9B.gguf`) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Lo unico documentado es que el modelo es una cuantizacion de `dendriteholdings/Affine-9B-head`, con relacion `quantized` respecto al modelo base, y que el proceso de cuantizacion se realizo en el marco del subnet Ingot de Bittensor.

La innovacion tecnica destacable no esta en el entrenamiento sino en el procedimiento de evaluacion: el validador compara las distribuciones de probabilidad del siguiente token del modelo cuantizado frente al profesor en BF16, token a token sobre las respuestas de cada dominio, ponderando los dominios por su peso en las muestras, y usa la divergencia KL como metrica de fidelidad. El modelo ganador obtuvo KL 0,08667 frente a 0,10202 del modelo anterior. El GGUF emplea el layout y el tokenizador de `dendriteholdings/Ingot-genesis-Affine-9B-4GB`, pero con pesos propios del minero, y requiere el fork de llama.cpp de DendriteLabs en el commit `40e2018`.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Compatibilidad declarada con endpoints (`endpoints_compatible`).
- Capacidad de tool calling, agentes, razonamiento, codigo o matematicas: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Evaluacion de tecnicas de cuantizacion: el modelo sirve como referencia reproducible para medir la divergencia KL frente a un profesor BF16 y comparar metodos de cuantizacion en un entorno competitivo como Ingot.
- Investigacion sobre fidelidad de cuantizacion: permite estudiar como se degrada la distribucion de siguiente token al reducir precision, usando la metrica documentada (KL por token de respuesta, ponderada por dominio).
- Despliegue local en GPU de consumo: con 4,1 GB de repositorio y unos 8,95 mil millones de parametros, el GGUF es viable en tarjetas con 8-12 GB de VRAM usando el fork de DendriteLabs de llama.cpp con `-ngl 99` y `-fa on`.
- Servidor de inferencia ligero: `llama-server` con `--jinja` permite exponer el modelo como API compatible con endpoints para pruebas internas de integracion.
- Banco de pruebas de compatibilidad de runtimes: util para validar forks de llama.cpp y detectar diferencias de comportamiento entre llama.cpp estandar y el fork de DendriteLabs en el commit `40e2018`.
- Comparacion de sumisiones en subnets de Bittensor: sirve como caso de estudio de como se estructura un mirror publico de una sumision ganadora y que metadatos acompanan al proceso de evaluacion.

## Benchmarks y rendimiento

| Metrica | Ingot-V-Affine-9B | Modelo anterior ("king") |
|---|---|---|
| KL(profesor ‖ modelo), evaluacion ganadora | 0,08667 | 0,10202 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 8,95 mil millones de parametros en GGUF y un repositorio de 4,1 GB, el peso en disco sugiere una cuantizacion de aproximadamente 4 bits, lo que situa la inferencia en torno a 5-6 GB de VRAM mas overhead de contexto.
- GPU recomendadas: no especificadas por el autor; el comando de ejemplo usa `-ngl 99`, es decir, descarga completa de capas en GPU.
- Cabe en GPU de consumo: previsiblemente si, en tarjetas de 8 GB o mas, aunque el dato no esta confirmado en la informacion proporcionada.
- Opciones de despliegue: llama.cpp en el fork de DendriteLabs (https://github.com/DendriteLabs/llama.cpp), commit `40e2018879d328e41cb0695ecaa862755172612c`, compilado con `-DGGML_CUDA=ON`; servidor con `build/bin/llama-server -m Ingot-V-Affine-9B.gguf -ngl 99 -fa on --jinja`. llama.cpp estandar no ejecuta el modelo segun la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-V-Affine-9B | 8.953.803.264 | no disponible | KL 0,08667 frente al profesor | no disponible | GGUF en Hugging Face, requiere fork de llama.cpp |
| dendriteholdings/Affine-9B-head | no disponible | no disponible | no disponible | no disponible | modelo base en Hugging Face |
| dendriteholdings/Ingot-genesis-Affine-9B-4GB | no disponible | no disponible | no disponible | no disponible | GGUF en Hugging Face; comparte layout y tokenizador |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria fuera de la familia Affine/Ingot.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de usarlo en produccion.
- Idiomas soportados no disponibles: no hay garantia de cobertura multilingue.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas de contexto largo.
- No funciona con llama.cpp estandar: requiere el fork de DendriteLabs en el commit `40e2018`; cualquier actualizacion del fork o del formato puede romper la compatibilidad.
- El modelo es una cuantizacion de un profesor: la divergencia KL de 0,08667 implica una degradacion medible de la distribucion de siguiente token respecto al modelo original en BF16.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos conocidos: no documentados.
- Los pesos son la subida literal del minero; el autor del mirror no ha realizado validacion adicional mas alla de la evaluacion del subnet.
- Ausencia de benchmarks estandar: no hay datos de MMLU, HumanEval ni similares que permitan comparar su calidad fuera de la metrica KL del subnet.

## Enlaces

- Hugging Face: https://huggingface.co/dendriteholdings/Ingot-V-Affine-9B
- Modelo base: https://huggingface.co/dendriteholdings/Affine-9B-head
- GGUF de referencia de layout y tokenizador: https://huggingface.co/dendriteholdings/Ingot-genesis-Affine-9B-4GB
- Fork de llama.cpp de DendriteLabs: https://github.com/DendriteLabs/llama.cpp
- Commit usado en la evaluacion: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
