# jakemoshel/kinglet-2b-mlx-4bit

## Resumen

Kinglet-2B MLX 4-bit es un paquete de pesos cuantizados en formato MLX (4 bits, grupos de 64) derivado de la fusión del adaptador de acciones Kinglet-2B sobre la base LiquidAI d1-2B. Lo publica el usuario jakemoshel como componente del proyecto OpenSkyDrive, un runner local para Apple Silicon que ejecuta un decodificador de acciones orientado a la selección de aplicaciones y la generación de capturas de pantalla en pruebas HTTP sintéticas.

El modelo no es un paquete autónomo: contiene únicamente los bloques del decodificador. El runner de OpenSkyDrive descarga por separado la base fijada (visión, embeddings, readout y código del modelo) y un checkpoint de temporización adicional. La arquitectura subyacente es la de LiquidAI d1-2B, con 229.794.560 parámetros en los pesos del repositorio y un tamaño de repo de 0,8 GB.

Su relevancia es acotada: se trata de una conversión de cuantización específica para Apple Silicon (MLX) con validación empírica muy limitada (24 ensayos sintéticos en un M4), pensada para reducir latencia de inferencia local en el pipeline de OpenSkyDrive, no como modelo generalista de propósito abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador transformer (base LiquidAI d1-2B); solo bloques del decodificador en este paquete |
| Parametros totales | 229.794.560 (metadatos del Hub para los pesos incluidos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine 4-bit, grupos de 64 |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (LFM Open License, con límites de uso comercial) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El paquete parte de LiquidAI d1-2B, sobre el que se fusionó el adaptador de acciones Kinglet-2B (repositorio sahilmahendrakar/Kinglet-2B, rama `action`). Tras la fusión, se convirtieron las matrices elegibles del decodificador a pesos MLX affine de 4 bits con tamaño de grupo 64. No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

La innovación técnica principal es la cuantización MLX 4-bit orientada a Apple Silicon, que reduce el peso en disco a 0,8 GB y permite ejecutar el decodificador en memoria unificada de chips M-series. La validación publicada compara la salida con la línea base BF16 en 24 ensayos HTTP sintéticos con elecciones de aplicación repetidas y capturas generadas: la latencia mediana bajó de 417,5 ms a 394,4 ms y el cambio absoluto máximo de probabilidad fue de 0,012. Estas pruebas excluyen el arranque y no establecen precisión ni seguridad generales.

## Capacidades

- Decodificación de acciones dentro del pipeline OpenSkyDrive (selección de aplicación y generación de capturas en pruebas HTTP sintéticas).
- Inferencia local en Apple Silicon mediante la librería MLX.
- No se documentan capacidades de generación de texto general, razonamiento, código, matemáticas, visión, tool calling, agentes, multilingüismo ni modo de pensamiento en este paquete; la visión y los embeddings residen en la base descargada por separado.
- El paquete no incluye código del modelo ni readout: requiere el runner de OpenSkyDrive y el checkpoint de temporización.

## Casos de uso

- Automatización de acciones locales en macOS: el decodificador elige la siguiente acción (aplicación, captura) dentro del runner OpenSkyDrive, aprovechando la cuantización 4-bit para caber en memoria unificada de un Mac M-series.
- Evaluación de latencia en pipelines de agentes de escritorio: sirve para medir el coste del decodificador de acciones en un bucle local, con la referencia de 394,4 ms de mediana en el M4 del autor.
- Prototipado de agentes de interfaz gráfica: integrado en OpenSkyDrive, permite experimentar con selección de aplicaciones y generación de capturas antes de escalar a modelos mayores.
- Comparación de cuantizaciones MLX: útil como caso de estudio de conversión affine 4-bit (grupos de 64) frente a BF16, con la métrica de deriva de probabilidad (0,012 máximo absoluto) como referencia.
- Despliegue offline en equipos Apple: al no requerir GPU dedicada ni servicios en la nube, encaja en entornos de desarrollo con restricciones de conectividad.
- Investigación reproducible sobre adaptadores de acciones: el paquete fija las revisiones de la base y del adaptador, lo que facilita reproducir la fusión y la cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada es la comparación sintética frente a BF16: latencia mediana de 394,4 ms frente a 417,5 ms y cambio absoluto máximo de probabilidad de 0,012 en 24 ensayos HTTP en un M4.

## Requisitos de hardware

- VRAM/memoria: el repo ocupa 0,8 GB en disco; la inferencia completa requiere además la base LiquidAI d1-2B y el checkpoint de temporización descargados por el runner, cuyo tamaño no está disponible.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada; el autor reporta pruebas en un M4 Mac. No se documenta soporte para A100, H100 ni RTX 4090.
- GPU de consumo: apto para Mac con chip M-series; no se documenta compatibilidad con GPU NVIDIA de consumo.
- Despliegue: librería MLX y runner OpenSkyDrive (documentación en `docs/local-mlx.md`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: mediana de 394,4 ms en 24 ensayos sintéticos en un M4, excluyendo el arranque. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jakemoshel/kinglet-2b-mlx-4bit | 229.794.560 (pesos del repo) | no disponible | MLX affine 4-bit, grupos de 64 | lfm1.0 | Hub, 0 descargas, 0 likes |
| LiquidAI/d1-2B | no disponible | no disponible | BF16 (base) | no disponible | Hub (base fijada) |
| sahilmahendrakar/Kinglet-2B | no disponible | no disponible | adaptador de acciones | no disponible | Hub (adaptador) |

No se dispone de datos de rendimiento comparativos entre estas variantes más allá de la comparación BF16 frente a 4-bit reportada por el autor.

## Limitaciones y advertencias

- Paquete incompleto: solo contiene bloques del decodificador; sin la base, el readout, el código del modelo y el checkpoint de temporización no es ejecutable.
- Validación muy limitada: 24 ensayos sintéticos en un único M4; el propio autor indica que no establece precisión ni seguridad generales para acciones automatizadas.
- Riesgo de alucinación y de acciones incorrectas en entornos reales no evaluado.
- Licencia lfm1.0 con límites de uso comercial: revisar el archivo LICENSE antes de cualquier despliegue productivo.
- Idiomas soportados no documentados.
- Longitud de contexto no documentada.
- No aplicar de nuevo el adaptador de acciones: ya está fusionado en estos pesos.
- Revisar el código Python upstream del runner antes de cargar el modelo.
- Repositorio sin descargas ni likes en el momento de la consulta; sin mantenimiento ni soporte documentado.

## Enlaces

- Hugging Face: https://huggingface.co/jakemoshel/kinglet-2b-mlx-4bit
- Modelo base: https://huggingface.co/LiquidAI/d1-2B
- Adaptador Kinglet: https://huggingface.co/sahilmahendrakar/Kinglet-2B
- Runner OpenSkyDrive (documentación MLX local): https://github.com/jakemoshel/opensky/blob/main/docs/local-mlx.md
