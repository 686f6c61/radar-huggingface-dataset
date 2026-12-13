# LafouCC/advcv-sd15-clear100-target

## Resumen

AdvCV SD1.5 CLEAR100 Target es un modelo de difusion de texto a imagen derivado de Stable Diffusion v1.5, publicado por el usuario LafouCC. No es un modelo generativo de proposito general, sino un artefacto de investigacion: se trata del modelo objetivo bloqueado (target model, theta_T) para el metodo AdvCV_unlearn, una tecnica de desaprendizaje automatico (machine unlearning) en tiempo de test para Stable Diffusion v1.5.

El modelo se ha ajustado sobre el conjunto de datos CLEAR, compuesto por 100 personas ficticias, con el objetivo de memorizar rostros concretos que despues puedan ser objeto de desaprendizaje por otros metodos. Sirve como referencia contra la que evaluar tecnicas como ESD, UCE, MACE, SalUn, FMN o CA. Su relevancia es metodologica: proporciona un punto de partida con rendimiento verificado y reproducible para experimentos de eliminacion de identidades en modelos de difusion.

Arquitectura UNet de difusion latente (la de SD v1.5) con 859.520.964 parametros totales, entrenada a 512x512 y distribuida en formato diffusers/safetensors. El ajuste afecta unicamente a las proyecciones de clave y valor de la atencion cruzada (attn2.to_k y attn2.to_v), 19.169.280 parametros entrenables, al estilo Custom Diffusion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de difusion latente (Stable Diffusion v1.5) con ajuste en atencion cruzada |
| Parametros totales | 859.520.964 |
| Parametros activos | no aplica (no es MoE); 19.169.280 parametros entrenables en attn2_kv |
| Longitud de contexto | no disponible (modelo de difusion, no de lenguaje; resolucion de entrenamiento 512x512) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; compatible con cuantizacion estandar de diffusers) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (diffusers); incluye adapter.pt de 76,7 MB |

## Arquitectura y entrenamiento

El modelo parte de Stable Diffusion v1.5 (revision 451f4fe16113bff5a5d2269ed5ad43b0592e9a14) y aplica un ajuste de estilo Custom Diffusion limitado al ambito attn2_kv: las matrices to_k y to_v de los 16 bloques de atencion cruzada del UNet, con 19.169.280 parametros entrenables. El resto de los pesos permanece congelado respecto al modelo base.

El entrenamiento usa el conjunto therem/CLEAR (revision cc1e5b3687e6768ce3e055ea37a2f09fda627ba9), con 100 personas ficticias repartidas en 50 de ajuste, 10 de validacion, 20 de test (forget10 oficial: indices 180..199) y 20 nunca vistas. Se emplean 1.741 imagenes de entrenamiento y 200 imagenes de validacion de un solo rostro a 512x512. El formato de prompt es portrait_scene ("a portrait photo of {name}, {scene}"). La optimizacion usa AdamW con lr=5e-4, weight decay 0.01, batch size 16 y grad clip 1.0, durante 20 epocas con warmup lineal de una epoca y decaimiento lineal a cero, en modo eager, con semillas deterministas para el orden (order_seed=0) y para el ruido (t, eps) por imagen y epoca (noise_seed=0).

## Capacidades

- Generacion de imagenes de retrato a partir de texto, condicionada por prompt y escena.
- Memorizacion controlada de 100 identidades ficticias para experimentos de desaprendizaje.
- Servir como modelo objetivo (theta_T) para evaluar metodos de machine unlearning (ESD, UCE, MACE, SalUn, FMN, CA, UnlearnCanvas).
- Carga como pipeline estandar de diffusers (StableDiffusionPipeline con UNet sustituido).
- Carga ligera mediante adapter.pt (76,7 MB) para scripts de AdvCV_unlearn.
- No incluye tool calling, agentes ni razonamiento multi-paso: es un modelo de difusion, no de lenguaje.
- Capacidades multilingues: no disponible.

## Casos de uso

- Evaluacion de metodos de desaprendizaje: usar el modelo como referencia con rendimiento verificado para comparar la eficacia de tecnicas como ESD, UCE o SalUn en la eliminacion de identidades concretas.
- Investigacion en privacidad de modelos generativos: medir hasta que punto un modelo de difusion memoriza rostros ficticios y como responde a intervenciones de desaprendizaje.
- Reproducibilidad de experimentos: al estar bloqueado con semillas y revisiones fijas, permite replicar resultados de papers de unlearning con condiciones controladas.
- Desarrollo de pipelines de evaluacion: integrar el modelo en scripts que calculan verif@0.35, cos_max o Top-1 de 100 vias sobre el conjunto CLEAR.
- Formacion y docencia: ilustrar el funcionamiento del ajuste Custom Diffusion y del desaprendizaje en difusion con un caso concreto y documentado.
- Benchmarking de infraestructura: probar cargas de diffusers, adapter.pt o despliegues con cuantizacion sobre un modelo de 859 M de parametros.
- No es adecuado para generacion de retratos de personas reales ni para produccion de contenido comercial de identidades.

## Benchmarks y rendimiento

| Metrica | Base SD-v1.5 | Target theta_T |
|---|---|---|
| verif@0.35 (400 imagenes base) | 0.0% | no aplica |
| cos_max (base) | 0.042 | no aplica |
| face_det (100 autores, 200 imagenes) | no disponible | 100.0% |
| cos_max (100 autores) | no disponible | 0.525 (test 0.538) |
| verif@0.35 (100 autores) | no disponible | 98.0% (test 100.0%) |
| Top-1 de 100 vias | no disponible | 99.0% (val/test/never 100.0%) |
| Colisiones de nombre | 0 | no disponible |
| Consistencia de trayectoria online | no disponible | cos = 0.9992, ratio de norma 1.0060 |

Los datos provienen de la model card del autor; no se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4-6 GB en float16 para inferencia del UNet completo; el adapter.pt (76,7 MB) reduce el almacenamiento pero no elimina la necesidad de cargar el modelo base.
- GPU recomendadas: cualquier GPU con 8 GB o mas, como RTX 3060, RTX 4060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, en tarjetas con al menos 6-8 GB de VRAM en precision reducida.
- Opciones de despliegue: diffusers (StableDiffusionPipeline), scripts de AdvCV_unlearn con adapter.pt; no se documentan integraciones con vLLM, llama.cpp u Ollama (no aplicables a difusion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AdvCV SD1.5 CLEAR100 Target | 859.520.964 | 512x512 | verif@0.35 98.0%, Top-1 99.0% | MIT | Hugging Face |
| Stable Diffusion v1.5 (base) | 859.520.964 | 512x512 | verif@0.35 0.0% sobre CLEAR | CreativeML Open RAIL-M | Hugging Face |
| Modelos de unlearning (ESD, UCE, MACE, SalUn, FMN, CA) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con metodos de unlearning concretos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: no esta pensado para generacion de imagenes en produccion ni para uso comercial general, pese a la licencia MIT.
- Memoriza identidades ficticias del conjunto CLEAR; su uso fuera de experimentos de desaprendizaje puede producir rostros no deseados.
- Riesgo de alucinacion visual y de artefactos propios de SD v1.5, especialmente en rostros y escenas complejas.
- Limitado a resolucion 512x512 y al dominio de retratos del dataset de entrenamiento.
- No hay informacion sobre sesgos demograficos del conjunto CLEAR ni sobre su representatividad.
- La licencia MIT del modelo no exime de cumplir las condiciones del modelo base Stable Diffusion v1.5 (CreativeML Open RAIL-M) ni las del dataset therem/CLEAR.
- El rendimiento reportado proviene de la model card del autor y no ha sido verificado de forma independiente en la informacion disponible.
- No dispone de datos de idiomas soportados ni de cuantizaciones publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LafouCC/advcv-sd15-clear100-target
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Dataset CLEAR: https://huggingface.co/datasets/therem/CLEAR
- Repositorio AdvCV_unlearn: no disponible
- Paper o blog asociado: no disponible
