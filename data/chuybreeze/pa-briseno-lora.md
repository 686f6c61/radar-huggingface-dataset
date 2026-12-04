# ChuyBreeze/pa-briseno-lora

## Resumen

Pa Briseno es un LoRA de personaje para FLUX.1-dev, el modelo de generacion de imagenes de Black Forest Labs. Lo desarrolla el usuario ChuyBreeze y reproduce la apariencia de una persona real, un hombre mayor de pelo gris corto y perilla gris-blanca, a partir de fotogramas extraidos de videos familiares. No es un modelo de lenguaje ni un modelo fundacional: es un adaptador de bajo rango que se aplica sobre los pesos de FLUX.1-dev para condicionar la generacion hacia un sujeto concreto.

El adaptador se entreno el 27 de noviembre de 2026 con el entrenador ostris/flux-dev-lora-trainer en Replicate, con 1000 pasos y rango 16, partiendo de 16 fotogramas de videos de rancho y trailer de la familia. El repositorio ocupa 0,2 GB y contiene un unico archivo safetensors.

Su relevancia es limitada y muy especifica: se trata de un uso personal y familiar, compartido por la propia familia del retratado con su conocimiento y permiso, para una serie de proyectos creativos sobre aventuras de ovejas. No esta pensado como herramienta general ni como base para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre FLUX.1-dev (transformer de difusion) |
| Parametros totales | no disponible (adaptador de rango 16; el modelo base FLUX.1-dev tiene 12 000 millones) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los prompts de FLUX.1-dev se escriben en ingles) |
| Licencia | other (uso personal y familiar segun el autor) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre FLUX.1-dev, un transformer de difusion con arquitectura de flujo (flow matching) y atencion conjunta texto-imagen. El LoRA modifica un subconjunto de las matrices de pesos del modelo base para especializarlo en un unico sujeto, sin reentrenar el modelo completo.

El entrenamiento se realizo el 27 de noviembre de 2026 en Replicate con el entrenador ostris/flux-dev-lora-trainer, durante 1000 pasos, a partir de 16 fotogramas extraidos de videos familiares de rancho y trailer. No se documentan en la model card la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas adicionales. La palabra de activacion es `PABRISENO1`.

## Capacidades

- Generacion de imagenes del sujeto retratado cuando se incluye la palabra de activacion `PABRISENO1` en el prompt.
- Reproduccion consistente de rasgos fisicos concretos: pelo gris corto, perilla gris-blanca corta, piel morena, chaqueta azul-gris sobre sudadera gris y camiseta blanca.
- Integracion con el resto de capacidades de FLUX.1-dev, incluido el control por prompt de escena, estilo e iluminacion.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de imagen.
- No dispone de capacidades multilingues documentadas; los prompts se gestionan a traves del codificador de texto de FLUX.1-dev.
- No dispone de modo de razonamiento, vision ni audio.

## Casos de uso

- Serie creativa familiar de aventuras de ovejas: el LoRA mantiene la identidad visual del personaje entre ilustraciones y planos, lo que permite construir una narrativa grafica coherente con un unico sujeto reconocible.
- Ilustracion de recuerdos familiares: a partir de los fotogramas originales se pueden generar escenas nuevas con el mismo personaje para albums o regalos, siempre dentro del circulo familiar.
- Storyboards de proyectos personales: el adaptador permite fijar el aspecto del protagonista en bocetos sucesivos sin reescribir la descripcion fisica en cada prompt.
- Retratos estilizados: combinado con prompts de estilo (acuarela, comic, pintura digital) se obtienen versiones artisticas del sujeto manteniendo sus rasgos.
- Pruebas de concepto de animacion: generar fotogramas clave con identidad consistente antes de abordar una animacion mas costosa.
- Material promocional de proyectos familiares: carteles o portadas para la serie de ovejas con el personaje claramente identificable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0,2 GB, pero requiere cargar el modelo base FLUX.1-dev completo para la inferencia.
- FLUX.1-dev en precision completa (bf16) ocupa aproximadamente 24 GB de VRAM; con cuantizacion a 8 bits baja a unos 12-16 GB y en versiones GGUF cuantizadas puede ajustarse a 8-12 GB.
- GPU recomendadas: A100 o H100 para inferencia sin cuantizar y por lotes; RTX 4090 (24 GB) para bf16; RTX 3090 y RTX 4080 para cuantizacion 8 bits.
- Cabe en GPU de consumo con cuantizacion: RTX 3060 de 12 GB o superior con GGUF Q8 o inferior.
- Opciones de despliegue: ComfyUI, diffusers con el cargador de LoRA, Automatic1111 y Forge; tambien es posible servirlo en Replicate, que fue la plataforma de entrenamiento.
- No se dispone de datos de latencia ni throughput en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pa-briseno-lora | FLUX.1-dev | LoRA rango 16 | no aplica | other (uso personal) | Hugging Face, 0 descargas |
| FLUX.1-dev | FLUX.1 | 12 000 millones | no aplica | no comercial | Hugging Face, muy extendido |
| Otros LoRA de personaje para FLUX.1-dev | FLUX.1-dev | rango variable (16-64) | no aplica | variable | Hugging Face y Civitai |

La comparativa con otros LoRA de personaje es generica: no se dispone de datos de rendimiento ni de benchmarks que permitan una comparacion cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Se trata de la imagen de una persona real. El autor prohibe explicitamente usarla para suplantar su identidad; cualquier uso fuera del circulo familiar es inapropiado.
- Licencia "other" sin texto legal completo en la model card: no hay terminos claros para uso comercial, por lo que debe considerarse no apto para produccion.
- El entrenamiento con solo 16 imagenes aumenta el riesgo de sobreajuste y de reproducir poses o fondos de los fotogramas originales.
- Puede generar representaciones inexactas o poco favorecedoras del sujeto, con alucinaciones de rasgos o vestimenta.
- Sin datos publicados de sesgos, evaluaciones de seguridad ni pruebas de robustez.
- El modelo base FLUX.1-dev tiene licencia no comercial, lo que limita adicionalmente cualquier uso comercial del adaptador.
- Sin descargas ni validacion de la comunidad: no hay evidencia externa de calidad o estabilidad.
- No dispone de soporte multilingue documentado; los prompts deben formularse en ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ChuyBreeze/pa-briseno-lora
- Modelo base FLUX.1-dev: https://huggingface.co/black-forest-labs/FLUX.1-dev
- Entrenador utilizado (ostris/flux-dev-lora-trainer): https://github.com/ostris/ai-toolkit
- Plataforma de entrenamiento: https://replicate.com
