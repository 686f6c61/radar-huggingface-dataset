# amkyawdev/amk-mft-bitnet-myanmar-demo

## Resumen

AMK-MFT BitNet Myanmar demo adapter es un adaptador LoRA experimental publicado por el usuario amkyawdev sobre el modelo base microsoft/bitnet-b1.58-2B-4T, un transformer de 2.000 millones de parametros con pesos ternarios (1,58 bits). El adaptador se ha entrenado especificamente para el idioma birmano (Myanmar) sobre una muestra de solo 12 registros, durante 40 pasos en una GPU Kaggle Tesla T4 con el modelo base congelado.

El repositorio incluye 120 tensores LoRA distribuidos en las proyecciones q_proj y v_proj de 30 capas, junto con un formato de empaquetado propio denominado AMK-MFT (archivos .mnr y UMNF). El autor lo etiqueta explicitamente como demo, no apto para produccion, y advierte de que no es un checkpoint PEFT estandar, no contiene los pesos base y no implementa cargador para Android ni kernels ARM64.

Su relevancia es limitada: se trata de una prueba de concepto de ajuste fino sobre BitNet en un idioma de bajos recursos, no de un modelo desplegable. El tamano del repositorio es de 0,0 GB y no se ha publicado pipeline, licencia ni idiomas soportados en la metadata de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con pesos ternarios (BitNet b1.58) sobre el que se aplica un adaptador LoRA; el modelo base es microsoft/bitnet-b1.58-2B-4T |
| Parametros totales | 2B en el modelo base (no disponible el numero exacto de parametros del adaptador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos ternarios del modelo base (1,58 bits); el adaptador LoRA se distribuye en safetensors sin cuantizacion especificada |
| Idiomas soportados | Birmano (Myanmar) como objetivo del ajuste; no se declaran idiomas oficiales en la metadata |
| Licencia | no disponible |
| Formato de pesos | safetensors (adapter_model.safetensors), JSON de configuracion (adapter_config.json), paquete MNR (.mnr) y ZIP con UMNF/MNR |

## Arquitectura y entrenamiento

El adaptador se aplica sobre microsoft/bitnet-b1.58-2B-4T, un modelo base de 2.000 millones de parametros con pesos ternarios de 1,58 bits, disenado para inferencia de bajo coste computacional. El ajuste consiste en un LoRA por capas con 120 tensores en las proyecciones q_proj y v_proj de 30 capas, manteniendo congelados los pesos del modelo base. La huella del modelo base registrada es sha256:07593c3e429d485f071007d69a2e37a58f8e6f6a87f85dec7a00c3bea8a570ec.

El entrenamiento se realizo en una Kaggle Tesla T4 durante 40 pasos sobre una muestra de 12 registros en birmano. Las metricas de validacion reportadas son: perdida de validacion 2,0643, perplejidad de validacion 7,8795 y precision de token en validacion 0,6044. Se supero una puerta de calidad definida como val_loss <= 10,0. No se especifica el numero total de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El adaptador utiliza un formato propio AMK-MFT que no es compatible con PEFT estandar.

## Capacidades

- Generacion de texto en birmano (Myanmar) como objetivo declarado del ajuste, aunque el autor indica que es solo una demo y no tiene calidad de produccion.
- Ajuste fino sobre el modelo base BitNet b1.58 de 2B, que hereda las capacidades generales del modelo base (no documentadas en la ficha).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el foco declarado es el birmano.
- Capacidades especiales: no se declaran modo de razonamiento, vision ni audio.
- Inferencia: el autor advierte explicitamente de que no se reclama ninguna inferencia funcional, ya que no se implementan cargador para Android ni kernels ARM64.

## Casos de uso

- Prueba de concepto de ajuste fino en idiomas de bajos recursos: el adaptador sirve para validar un flujo de entrenamiento LoRA sobre BitNet b1.58 con un dataset minimo en birmano, midiendo perdida y perplejidad en validacion antes de escalar a un corpus mayor.
- Investigacion sobre formatos de empaquetado propios: el repositorio incluye los formatos MNR y UMNF, utiles para estudiar empaquetado de adaptadores y su portabilidad a entornos con recursos limitados.
- Experimentacion academica con pesos ternarios: permite evaluar como responde un modelo BitNet de 2B a un ajuste LoRA de 40 pasos en una GPU consumer (Tesla T4), como referencia para disenar experimentos posteriores.
- Base para futuros adaptadores en birmano: los 120 tensores LoRA y la configuracion AMK-MFT pueden reutilizarse como plantilla para entrenamientos mas largos y con mas datos, siempre que se implemente un cargador compatible.
- Estudio de reproducibilidad: el repositorio incluye training_summary.json con metricas y hashes, lo que permite reproducir el entrenamiento y verificar la huella del modelo base.
- Evaluacion de viabilidad de despliegue en Android/ARM64: aunque el autor indica que no hay kernels implementados, el diseno del paquete apunta a un caso de uso futuro de inferencia en dispositivos moviles con pesos ternarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las unicas metricas reportadas son de validacion durante el entrenamiento:

| Metrica | Valor |
|---|---|
| Perdida de validacion | 2,0643 |
| Perplejidad de validacion | 7,8795 |
| Precision de token en validacion | 0,6044 |
| Pasos de entrenamiento | 40 |
| Registros de entrenamiento | 12 |
| Puerta de calidad (val_loss <= 10,0) | Superada |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo base BitNet b1.58 de 2B con pesos ternarios requiere poca memoria, pero no se han publicado cifras concretas para este adaptador.
- GPU recomendadas: no disponible. El entrenamiento se realizo en una Kaggle Tesla T4.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del modelo base (2B) y los pesos ternarios, pero no hay datos confirmados.
- Opciones de despliegue: no disponible. El autor advierte de que no se implementan cargador para Android ni kernels ARM64, y que no es un checkpoint PEFT estandar, por lo que no se garantiza compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| AMK-MFT BitNet Myanmar demo adapter | 2B (base) + LoRA | no disponible | no disponible | Hugging Face (repo vacio, 0 descargas) | Adaptador demo, no es modelo completo |
| microsoft/bitnet-b1.58-2B-4T | 2B | no disponible | no disponible | Hugging Face (modelo base oficial) | Modelo base con pesos ternarios 1,58 bits |
| Adaptadores LoRA PEFT estandar sobre BitNet | 2B (base) + LoRA | depende del base | depende del base | Hugging Face | Compatibles con PEFT; este adaptador usa formato propio AMK-MFT |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El autor indica explicitamente que es solo una demo y no tiene calidad de produccion.
- Entrenado sobre solo 12 registros y 40 pasos: el ajuste es minimo y no generaliza.
- No es un checkpoint PEFT estandar: requiere un cargador compatible con el formato AMK-MFT, que no se ha implementado para Android ni ARM64.
- No es un modelo completo: los pesos base no se incluyen en el repositorio.
- No se reclama ninguna inferencia funcional.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Idiomas soportados no declarados oficialmente en la metadata; el foco es el birmano.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.
- Repositorio con 0 descargas y 0 likes; sin pipeline declarado.
- El formato de pesos es propio y no estandar, lo que limita la interoperabilidad con herramientas habituales.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/amkyawdev/amk-mft-bitnet-myanmar-demo
- Proyecto AMK-MFT: https://huggingface.co/amkyawdev/amk-mft
- Modelo base: https://huggingface.co/microsoft/bitnet-b1.58-2B-4T
