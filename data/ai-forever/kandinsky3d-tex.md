# ai-forever/Kandinsky3D-tex

## Resumen

Kandinsky3D-tex es un modelo de difusion para texturizado de mallas 3D desarrollado por ai-forever (Sber AI). Forma parte de la familia Kandinsky3D y se distribuye como un pipeline de Diffusers (`Kandinsky3DTexturePipeline`) en formato safetensors. Su funcion es generar texturas para geometrias 3D a partir de una representacion visual del objeto, resolviendo el problema de producir apariencias superficiales realistas sobre mallas ya generadas.

El modelo cuenta con aproximadamente 6.370 millones de parametros totales, un tamano considerable que refleja la complejidad de la tarea: proyectar coherencia visual sobre superficies 3D requiere modelos de difusion de alta capacidad. El repo ocupa 27,1 GB, lo que confirma una carga de pesos en precision alta orientada a inferencia con GPU de gama alta.

Su relevancia actual radica en que completa la cadena de generacion 3D de la familia Kandinsky3D: una vez producido el modelo geometrico, este checkpoint anade textura, algo determinante para que los activos 3D sean utilizables en produccion. Publicado bajo licencia Apache 2.0, aunque con acceso restringido (gated) en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para texturizado 3D (pipeline Diffusers `Kandinsky3DTexturePipeline`) |
| Parametros totales | 6.370.166.912 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; la cuantizacion a int8/4 bits no esta documentada) |
| Idiomas soportados | no disponibles (modelo multimodal de imagen/3D, no orientado a texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 27,1 GB) |

## Arquitectura y entrenamiento

Se trata de un modelo de difusion especializado en texturizado 3D. Los metadatos del Hub indican que se integra en Diffusers mediante la clase `Kandinsky3DTexturePipeline`, lo que sugiere una arquitectura basada en difusion latente con proyecciones sobre la superficie de la malla. El tamano de peso, 6.370 millones de parametros, es coherente con un backbone de difusion de gran capacidad dedicado a mantener coherencia de textura en vistas o superficies multiples.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens o datos de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas concretas (decodificacion especulativa, atencion lineal, etc.). Estos datos deben consultarse en la model card oficial o en los articulos asociados a Kandinsky3D.

## Capacidades

- Texturizado de mallas 3D a partir de representaciones visuales del objeto.
- Generacion condicionada mediante el pipeline `Kandinsky3DTexturePipeline` de Diffusers.
- Integracion en flujos de generacion 3D de la familia Kandinsky3D (geometria + textura).
- Salida reproducible dentro del ecosistema Diffusers (safetensors).
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales: texturizado 3D; no se documentan modos de pensamiento (etiquetas think), vision 2D generica ni audio.

## Casos de uso

- Generacion de activos 3D para videojuegos: tras producir la malla con el modelo de geometria de Kandinsky3D, Kandinsky3D-tex genera la textura y devuelve un activo listo para importar en un motor (Unity, Unreal) sin trabajo manual de UV texturing.
- Prototipado rapido de productos: se modela una forma 3D y se le aplica textura realista para presentaciones de producto y renders de concepto en minutos.
- Augmentacion de catalogos de e-commerce 3D: texturizar automaticamente mallas de productos a partir de una imagen de referencia para visores web.
- Escenarios y entornos AR/VR: generar texturas coherentes sobre geometrias generadas proceduralmente para poblar entornos virtuales con apariencia consistente.
- Industria del diseno y arquitectura: aplicar materiales y superficies rapidas sobre maquetas 3D para validacion visual temprana.
- Investigacion en generacion 3D: servir como componente de texturizado controlable en pipelines experimentales, aprovechando la integracion en Diffusers para comparar metodos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con 6.370 millones de parametros en precision alta (bf16/fp16), la carga de pesos requiere aproximadamente 13 GB solo de pesos, mas activaciones y memoria intermedia del pipeline; se recomienda una GPU con 24 GB o mas, aunque la cifra exacta no esta documentada.
- GPU recomendadas (estimacion por tamano): NVIDIA A100 40/80 GB, H100, L40S; en consumer, RTX 4090 (24 GB) como minimo plausible.
- Uso en consumer GPU: probable en RTX 4090 y GPUs con 24 GB o mas; no se documenta soporte fiable en GPUs de 16 GB o menos sin cuantizacion.
- Opciones de despliegue: Diffusers (`Kandinsky3DTexturePipeline`), con servidores de inferencia compatibles con Diffusers; llama.cpp, Ollama y TGI no aplican a este tipo de modelo (no es un LLM).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kandinsky3D-tex | 6,37 B | no disponible | Apache 2.0 | Hugging Face (gated) |
| Alternativas de texturizado 3D | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de modelos equivalentes de texturizado 3D en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion visual: como modelo de difusion, puede generar texturas incoherentes o artefactos sobre superficies complejas; no se han documentado tasas de fallo.
- Sesgos: no hay informacion sobre sesgos en el dataset de entrenamiento.
- Idiomas y contexto: el modelo no es textual; no aplican limitaciones linguisticas, pero si la ausencia de documentacion sobre condiciones de entrada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso en Hugging Face es restringido (gated) y requiere aceptar las condiciones del repositorio.
- Caveats de produccion: el repo no publica informacion sobre cuantizacion, latencia ni requisitos exactos de VRAM; ademas, las descargas registradas son muy bajas (4) y el modelo se creo el 25-12-2026, por lo que existe poca evidencia comunitaria de su estabilidad en produccion.
- Dependencia de la cadena completa de Kandinsky3D: el texturizado requiere una malla de entrada generada previamente, por lo que su utilidad esta ligada al resto del pipeline.

## Enlaces

- Hugging Face: https://huggingface.co/ai-forever/Kandinsky3D-tex
- Documentacion de Diffusers (`Kandinsky3DTexturePipeline`): no disponible en la informacion proporcionada
- Papers, blogs, repositorios y demos adicionales: no disponibles en la informacion proporcionada
