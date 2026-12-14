# charles23r/kimi-k3-tiny-random-mxfp4

## Resumen

`charles23r/kimi-k3-tiny-random-mxfp4` es un repositorio de pruebas publicado por el usuario `charles23r` en Hugging Face. No es un modelo entrenado para generar texto util, sino un fixture de validacion: una version reducida y aleatoria ("tiny-random") de la arquitectura Kimi-K3 de Moonshot AI, con los expertos enrutados cuantizados en formato MXFP4 bajo `compressed-tensors` (`mxfp4-pack-quantized`). Su proposito es verificar que una implementacion lee correctamente el formato de pesos y reproduce los calculos de la referencia.

El punto de interes tecnico es que replica el esquema de cuantizacion que Moonshot AI emplea en Kimi-K3: cada experto enrutado (`w1`, `w2`, `w3`) se almacena como `weight_packed` con codigos `e2m1` (dos por byte, el primero en el nibble bajo) acompanado de `weight_scale` (un exponente E8M0 en `uint8` cada 32 entradas). El resto de tensores proviene de la version bf16 del mismo fixture. El modelo genera ruido por diseno: sirve para tests de implementacion, nunca para produccion.

El repositorio incluye `reference.json` con los ids de prompt, los 16 ids que `KimiK3ForConditionalGeneration` de `moonshotai/Kimi-K3` (commit `c7945ea`) continua de forma greedy y los cinco logits superiores tras el prompt, calculados en f32 sobre los pesos decodificados y alimentados token a token a traves de la cache con el kernel recurrente delta de `fla-core`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Kimi-K3 con expertos enrutados (MoE), configuracion `kimi_k3` de transformers |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (`mxfp4-pack-quantized`) en expertos enrutados; bf16 en el resto de tensores |
| Idiomas soportados | no disponible |
| Licencia | no disponible (el tokenizer se distribuye bajo Kimi K3 License, `LICENSE-Kimi-K3`) |
| Formato de pesos | safetensors con `weight_packed` (e2m1) y `weight_scale` (uint8 E8M0) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Kimi-K3 tal como la define `KimiK3ForConditionalGeneration` en `moonshotai/Kimi-K3`: un transformer con capas de mezcla de expertos (MoE) cuyos expertos enrutados se han cuantizado en MXFP4. La cuantizacion se aplico con los helpers MXFP4 de `compressed-tensors` 0.20.1, generando `weight_packed` con codigos `e2m1` (dos valores por byte, el primero en el nibble bajo) y `weight_scale` con un exponente E8M0 (`uint8`) por cada 32 entradas. El `config.json` declara el `quantization_config` de Kimi-K3 dentro de `text_config`, igual que el modelo original.

No hay entrenamiento real: los pesos son aleatorios y de tamano reducido, generados por el script `make_mxfp4_fixture.py` a partir de `charles23r/kimi-k3-tiny-random-bf16`. La referencia se ejecuto en f32 sobre los pesos decodificados, alimentando un token cada vez a traves de la cache con el kernel recurrente delta de `fla-core`. La separacion minima entre los dos mejores tokens en cualquier paso es de 0,017, por lo que la comparacion debe hacerse por ids exactos y logits con tolerancia de aproximadamente 1e-3.

## Capacidades

- Generacion de texto: tecnicamente ejecuta el pipeline `text-generation`, pero produce ruido aleatorio; no genera texto coherente.
- Validacion de implementaciones: comprueba que un runtime lee pesos MXFP4 (`mxfp4-pack-quantized`) y reproduce los logits de referencia.
- Pruebas de `compressed-tensors`: verifica la integracion de la version 0.20.1 y el esquema de escalas E8M0 cada 32 entradas.
- Pruebas de decodificacion con cache: valida el kernel recurrente delta de `fla-core` token a token.
- Compatibilidad con `transformers`: usa la configuracion `kimi_k3` y `KimiK3ForConditionalGeneration`.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento; no hay capacidades multilingues reales.

## Casos de uso

- Test de regresion de kernels MXFP4: comparar los ids generados y los logits del modelo contra `reference.json` para detectar desviaciones en la implementacion de decodificacion de codigos e2m1 y escalas E8M0.
- Validacion de integracion con `compressed-tensors`: ejecutar el modelo en un entorno con `compressed-tensors` 0.20.1 para confirmar que el cargador reconoce `weight_packed` y `weight_scale` en los expertos enrutados.
- Pruebas de compatibilidad de `transformers`: comprobar que la version instalada de `transformers` soporta la configuracion `kimi_k3` y carga el `quantization_config` dentro de `text_config`.
- Verificacion de kernels de atencion recurrente: usar la cache token a token con el kernel delta de `fla-core` y comparar los logits con la referencia en f32.
- Integracion continua de runtimes de inferencia: incluir el fixture en la bateria de tests de un servidor compatible con la API de endpoints para detectar roturas en el soporte de MXFP4.
- Pruebas de tokenizer: validar que el `tiktoken.model` y el `tokenizer_config.json` copiados de `moonshotai/Kimi-K3` (commit `0352df43ab9ad7b90c37b473adbcdda2d4a7a66b`) producen los ids esperados en `reference.json`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El modelo es un fixture aleatorio y no tiene rendimiento util que medir; la unica referencia numerica es la tolerancia de comparacion (ids exactos, logits dentro de aproximadamente 1e-3, separacion minima entre los dos mejores tokens de 0,017).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El recuento de parametros no esta verificado y no debe inferirse el tamano de los pesos ni la VRAM a partir de el.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: `transformers` con `compressed-tensors` 0.20.1 y `fla-core` para el kernel recurrente delta; el resto de runtimes (vLLM, llama.cpp, Ollama, TGI) no estan confirmados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Proposito |
|---|---|---|---|---|---|
| `charles23r/kimi-k3-tiny-random-mxfp4` | no disponible | no disponible | MXFP4 en expertos, bf16 en el resto | no disponible | Fixture de test |
| `charles23r/kimi-k3-tiny-random-bf16` | no disponible | no disponible | bf16 | no disponible | Fixture de test (origen) |
| `moonshotai/Kimi-K3` | no disponible | no disponible | no disponible | Kimi K3 License | Modelo real de Moonshot AI |

No hay datos suficientes para comparar rendimiento, contexto o numero de parametros entre estos modelos.

## Limitaciones y advertencias

- Genera ruido: los pesos son aleatorios y de tamano reducido; no debe usarse para texto, razonamiento ni ninguna tarea productiva.
- Licencia no disponible en el repositorio; el tokenizer se copia bajo la Kimi K3 License (`LICENSE-Kimi-K3`), lo que conviene revisar antes de cualquier redistribucion.
- El recuento de parametros no esta verificado y el tamano del repositorio es de 0,0 GB; no se deben inferir requisitos de memoria a partir de esos datos.
- La comparacion con la referencia exige tolerancias concretas (ids exactos, logits dentro de aproximadamente 1e-3) y depende de `compressed-tensors` 0.20.1 y `fla-core`; versiones distintas pueden producir desviaciones.
- No hay informacion sobre sesgos, idiomas soportados ni contexto maximo.
- El `quantization_config` se declara dentro de `text_config`, como en Kimi-K3; los cargadores que no esperen esa estructura pueden fallar al leerlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/charles23r/kimi-k3-tiny-random-mxfp4
- Fixture bf16 de origen: https://huggingface.co/charles23r/kimi-k3-tiny-random-bf16
- Modelo de referencia de Moonshot AI: https://huggingface.co/moonshotai/Kimi-K3
