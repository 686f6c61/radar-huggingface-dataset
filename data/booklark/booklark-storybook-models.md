# Booklark/booklark-storybook-models

## Resumen

Booklark/booklark-storybook-models es un repositorio de conversiones a MLX de modelos de generacion de imagenes y vectores pensado para ejecutarse en local dentro de la aplicacion iOS Booklark, que genera cuentos ilustrados en el dispositivo. El repositorio no contiene un unico modelo, sino dos carpetas con modelos diferenciados: `images/`, con una conversion de SANA-Sprint 0.6B para generar ilustraciones a 1024 px, y `vector/`, con una conversion a 4 bits de Unlimited-SVG para generar graficos vectoriales SVG.

La relevancia practica es que demuestra como empaquetar modelos de difusion y de generacion vectorial en formato MLX (Apple Silicon) con cuantizacion agresiva y componentes recortados, de forma que quepan y funcionen en un iPhone sin depender de la nube. El repo ocupa 5.0 GB, no tiene descargas ni likes registrados, y la licencia se declara como compuesta (Apache-2.0 para el modelo de imagenes y MIT para el de vectores).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SANA-Sprint 0.6B (difusion, text encoder Gemma-2) para `images/`; Unlimited-SVG para `vector/` |
| Parametros totales | 0.6B nominales en SANA-Sprint; no disponible para Unlimited-SVG |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (Gemma-2 text encoder y vector), mixta 4/8-bit (transformer de imagenes), fp16 (decoder) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (imagenes) y MIT (vectores), declarada como `apache-2.0-and-mit` |
| Formato de pesos | MLX (safetensors), con `manifest.json` por carpeta indicando tamano y sha256 |

## Arquitectura y entrenamiento

El componente `images/` deriva de SANA-Sprint 0.6B 1024px (Efficient-Large-Model/Sana_Sprint_0.6B_1024px_diffusers, revision aa76e7f4f4928f378716b6716a2130fba3caf5b1), un modelo de difusion de 0.6B de parametros para generacion de imagenes a 1024 px. La conversion aplica cuantizacion 4-bit al text encoder Gemma-2, cuantizacion mixta 4/8-bit al transformer, conserva solo el decoder DC-AE y trabaja en fp16. Ese recorte de componentes (eliminar encoder VAE y mantener solo el decoder) es la innovacion clave para reducir huella en dispositivo.

El componente `vector/` parte de baidu/Unlimited-SVG (MIT), convertido a 4 bits en MLX a partir de Xylolabs/Unlimited-SVG-MLX-4bit, e incluye tablas de posicion precalculadas. No se dispone de informacion sobre datasets de entrenamiento, numero de tokens, ni uso de RLHF/DPO para ninguno de los dos modelos.

## Capacidades

- Generacion de imagenes a 1024 px en local con SANA-Sprint 0.6B (ilustraciones de cuentos).
- Generacion de graficos vectoriales SVG con Unlimited-SVG.
- Inferencia on-device en iOS mediante MLX (Apple Silicon).
- Cuantizacion 4-bit y mixta 4/8-bit para reducir memoria.
- Sin informacion sobre tool calling, agentes, modo thinking, vision de entrada, audio ni capacidades multilingues.

## Casos de uso

- Generacion de ilustraciones de cuentos en una app iOS: el modelo SANA-Sprint 0.6B permite crear imagenes a 1024 px en el dispositivo sin llamadas a servidor, usando el decoder DC-AE recortado y cuantizacion mixta para caber en memoria de un iPhone.
- Generacion de graficos vectoriales en local: Unlimited-SVG en 4 bits permite producir SVG escalables para portadas, iconos o diagramas dentro de la app, con pesos ligeros y tablas de posicion precalculadas que aceleran la inferencia.
- Modo sin conexion: al ejecutarse en MLX sobre el dispositivo, ambos modelos funcionan sin red, util para apps de cuentos infantiles en avion, zonas rurales o entornos sin cobertura.
- Privacidad de contenido: las ilustraciones y vectores se generan localmente, evitando enviar prompts o datos del usuario a servicios externos.
- Prototipado de pipelines de generacion en Apple Silicon: el repo sirve como referencia de como convertir y cuantizar modelos de difusion y SVG a MLX con manifiestos de integridad (sha256).
- Empaquetado y verificacion de artefactos: el `manifest.json` por carpeta con tamano y sha256 facilita la distribucion y validacion de pesos en actualizaciones de la app.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: no disponible de forma explicita; el repo completo ocupa 5.0 GB, y cada componente es sustancialmente menor (SANA-Sprint 0.6B cuantizado y Unlimited-SVG en 4 bits).
- GPU recomendadas: Apple Silicon (serie M) y, por el tag `ios`, dispositivos iPhone/iPad con MLX; no se indica compatibilidad con GPU NVIDIA.
- Cabe en consumer GPU: si, en equipos Apple Silicon; en GPU NVIDIA no aplica directamente al formato MLX.
- Opciones de despliegue: MLX (libreria `mlx`), integracion en apps iOS; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Booklark/booklark-storybook-models | 0.6B (imagenes) + SVG | no disponible | MLX/safetensors | Apache-2.0 + MIT | HF, 0 descargas |
| SANA-Sprint 0.6B 1024px | 0.6B | no disponible | diffusers | Apache-2.0 | HF (origen) |
| Unlimited-SVG (baidu) | no disponible | no disponible | original | MIT | HF (origen) |
| Unlimited-SVG-MLX-4bit (Xylolabs) | no disponible | no disponible | MLX 4-bit | MIT | HF (origen) |

## Limitaciones y advertencias

- Repositorio sin descargas ni likes: no hay evidencia de uso en produccion ni validacion comunitaria.
- Licencia compuesta (`other`, `apache-2.0-and-mit`): hay que respetar por separado Apache-2.0 en `images/` y MIT en `vector/`, incluyendo `NOTICE` en vectores.
- Formato MLX: no es portable a GPU NVIDIA ni a frameworks como PyTorch/diffusers sin reconversion.
- Modelo de imagenes recortado (solo decoder DC-AE): no permite tareas que requieran el encoder VAE completo.
- Sin informacion sobre idiomas, sesgos, alucinacion ni calidad de salida; la evaluacion cualitativa queda pendiente.
- No se indican requisitos minimos de dispositivo iOS ni versiones de MLX compatibles.

## Enlaces

- Hugging Face: https://huggingface.co/Booklark/booklark-storybook-models
- SANA-Sprint 0.6B 1024px (origen): https://huggingface.co/Efficient-Large-Model/Sana_Sprint_0.6B_1024px_diffusers
- Unlimited-SVG (origen): https://huggingface.co/baidu/Unlimited-SVG
- Unlimited-SVG-MLX-4bit: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-4bit
