# dendriteholdings/Ingot-I-Affine-9B

## Resumen

Ingot-I-Affine-9B es un modelo de generación de texto en formato GGUF de aproximadamente 8,95 mil millones de parámetros, publicado por dendriteholdings como espejo público de una cuantización ganadora en Ingot, un subnet de Bittensor en el que los mineros cuantizan un modelo profesor fijo y el validador premia la copia que más se aproxima a él. El modelo deriva de dendriteholdings/Affine-9B-head y se distribuye con el layout y el tokenizador de dendriteholdings/Ingot-genesis-Affine-9B-6GB.

Su relevancia no radica en una arquitectura novedosa, sino en el proceso de cuantización verificado: la model card reporta una divergencia KL(profesor ‖ modelo) de 0,05498 por token de respuesta frente al profesor en BF16, frente a 0,18811 del modelo que venció en la misma evaluación. El repositorio ocupa 6,0 GB, lo que sitúa el archivo en el rango de una cuantización de aproximadamente 5-6 bits por peso.

No se dispone de información sobre arquitectura interna, composición del dataset de entrenamiento, idiomas soportados ni licencia, por lo que cualquier uso en producción exige verificar estos extremos directamente con el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: dendriteholdings/Affine-9B-head) |
| Parametros totales | 8.953.803.264 (aproximadamente 8,95 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (archivo de 6,0 GB; bits por peso no especificados) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (requiere fork de llama.cpp de DendriteLabs) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo: solo se indica que el modelo base es dendriteholdings/Affine-9B-head y que la relación con él es "quantized". El pipeline declarado es text-generation y la librería llama.cpp, con etiquetas gguf, ingot y bittensor.

El entrenamiento no sigue el esquema habitual de preentrenamiento más ajuste por preferencias: se trata de una cuantización competitiva. Un minero del subnet Ingot (hotkey `5DfQPFaiGnogCVsoakvwtZ1pqDoqjzwqckY6NpQExJDqJwwT`, uid 129) presentó la cuantización identificada como `05963d34-d1fe-4f6a-a567-8e0b1f461c2f`, que fue coronada. Los pesos publicados son exactamente los del envío del minero, byte a byte. La métrica de selección es la divergencia KL entre las distribuciones de siguiente token del profesor en BF16 y del modelo cuantizado, agregada por dominio y ponderada por la proporción de muestras de cada dominio.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en el Hub).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Ejecución mediante `llama-server` del fork de DendriteLabs de llama.cpp, con soporte de plantilla de chat vía `--jinja`.
- No se documentan capacidades de razonamiento explícito, código, matemáticas, visión, audio, tool calling ni agentes.
- No se documenta soporte multilingüe.

## Casos de uso

- Evaluación de fidelidad de cuantizaciones: usar el modelo como referencia para medir cuánto se degrada una cuantización adicional respecto al profesor BF16, replicando la métrica KL descrita en la model card.
- Investigación sobre subnets de Bittensor: analizar cómo se comporta un modelo seleccionado por una métrica de divergencia KL frente a criterios habituales de benchmark.
- Servicio de generación de texto autoalojado: desplegar el GGUF con `llama-server` en una GPU con suficiente VRAM para cargar 6,0 GB de pesos más la caché KV.
- Comparación de estrategias de cuantización: servir este modelo junto a otras cuantizaciones del mismo base y comparar salidas cualitativas y KL.
- Reproducción de resultados del subnet: recompilar el commit `40e2018` del fork y ejecutar la evaluación para verificar el valor KL de 0,05498 reportado.
- Integración en pipelines que ya usan el layout y el tokenizador de Ingot-genesis-Affine-9B-6GB: sustituir el archivo GGUF manteniendo el mismo formato de prompt y el mismo servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada es la divergencia KL frente al profesor BF16:

| Metrica | Valor |
|---|---|
| KL(profesor ‖ modelo), evaluacion ganadora | 0,05498 |
| KL(profesor ‖ modelo), modelo vencido en la misma evaluacion | 0,18811 |

## Requisitos de hardware

- VRAM estimada para inferencia: al menos 6,0 GB solo para los pesos; con caché KV y overhead de llama.cpp, se recomienda un mínimo de 8 GB y 12 GB o más para contextos largos.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM; para mayor throughput, A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090), siempre que se compile el fork con `-DGGML_CUDA=ON`.
- Opciones de despliegue: exclusivamente el fork de DendriteLabs de llama.cpp en el commit `40e2018`; llama.cpp estándar no ejecuta este archivo según la model card. El comando documentado es `build/bin/llama-server -m Ingot-I-Affine-9B.gguf -ngl 99 -fa on --jinja`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-I-Affine-9B | 8,95 mil millones | no disponible | KL 0,05498 frente al profesor | no disponible | GGUF en Hugging Face, requiere fork de llama.cpp |
| dendriteholdings/Ingot-genesis-Affine-9B-6GB | no disponible | no disponible | no disponible | no disponible | GGUF en Hugging Face, mismo layout y tokenizador |
| dendriteholdings/Affine-9B-head | no disponible | no disponible | no disponible | no disponible | modelo base referenciado |

No se dispone de datos suficientes para comparar con modelos de propósito general de tamaño equivalente.

## Limitaciones y advertencias

- Licencia no disponible: no puede asumirse uso comercial sin confirmación del autor.
- Idiomas soportados no disponibles: el comportamiento multilingüe es desconocido.
- Longitud de contexto no disponible: no debe planificarse su uso en tareas que dependan de ventanas largas sin verificarlo.
- Requiere un fork específico de llama.cpp (commit `40e2018`); llama.cpp estándar no ejecuta el archivo, lo que complica el despliegue y el mantenimiento.
- Al ser una cuantización, acumula el error de cuantización del profesor; la métrica KL de 0,05498 indica proximidad, no ausencia de degradación.
- Riesgo de alucinación no evaluado en la información disponible.
- Sesgos conocidos no documentados.
- El modelo proviene de un envío de minero en un subnet; no hay documentación de auditoría, filtrado de datos ni evaluación de seguridad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/dendriteholdings/Ingot-I-Affine-9B
- Modelo de referencia de layout y tokenizador: https://huggingface.co/dendriteholdings/Ingot-genesis-Affine-9B-6GB
- Fork de llama.cpp: https://github.com/DendriteLabs/llama.cpp
- Commit utilizado en la evaluación: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
