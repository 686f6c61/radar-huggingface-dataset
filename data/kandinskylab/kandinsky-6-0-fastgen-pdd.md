# kandinskylab/Kandinsky-6.0-FastGen-PDD

## Resumen

Kandinsky-6.0-FastGen-PDD es un modelo de generacion de video a partir de texto (text-to-video) desarrollado por el laboratorio kandinskylab. Se trata de una destilacion del modelo base Kandinsky-6.0-Pro-5s-Diffusers, orientada a la generacion en pocos pasos (few-step) mediante la tecnica PDD (Progressive Distillation Distillation, segun la nomenclatura del repositorio) y optimizada para el pipeline de inferencia FastGen. El modelo se distribuye con licencia MIT, aunque el acceso al repositorio esta restringido (gated) y requiere aceptar condiciones en Hugging Face.

El modelo resuelve el problema de la latencia en la generacion de video con modelos de difusion: al destilar el modelo Pro de referencia, permite obtener clips de video de 5 segundos con un numero reducido de pasos de muestreo, lo que reduce el coste computacional de la inferencia. El repositorio ocupa 69,8 GB, lo que sugiere pesos en precision alta (probablemente bf16 o fp16) o multiples variantes de pesos incluidas.

La relevancia actual del modelo radica en la tendencia hacia modelos de video cada vez mas eficientes y accesibles para produccion, donde la latencia y el coste por clip son factores criticos. La integracion con la libreria fastgen y el ecosistema diffusers indica compatibilidad con pipelines estandar de generacion de video, aunque no se han publicado detalles tecnicos completos en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion para video, destilado del modelo base Kandinsky-6.0-Pro-5s-Diffusers) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (generacion de video de 5 segundos) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; repo de 69,8 GB) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna en la informacion proporcionada. Por la naturaleza del modelo (text-to-video, base Kandinsky-6.0-Pro-5s-Diffusers, libreria fastgen, tags de diffusers y distillation), se trata de un modelo de difusion para generacion de video destilado para inferencia en pocos pasos. El modelo base genera clips de 5 segundos, y esta variante FastGen-PDD aplica una tecnica de destilacion progresiva (referenciada como PDD) para reducir el numero de pasos de muestreo necesarios.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO (poco habituales en modelos de difusion). Las referencias a papers (arXiv:2610.05608 y arXiv:2607.26004) aparecen en los tags del repositorio, pero su contenido no esta disponible en la informacion proporcionada.

## Capacidades

- Generacion de video a partir de texto (text-to-video) con clips de 5 segundos.
- Generacion en pocos pasos (few-step) gracias a la destilacion, lo que reduce el coste de inferencia frente al modelo Pro de referencia.
- Integracion con el ecosistema diffusers y la libreria fastgen.
- Los tags del repositorio incluyen audio-generation y text-to-audio-video, lo que sugiere capacidad potencial de generar audio o video con audio, aunque no se detalla en la informacion disponible.
- Soporte de tool calling / function calling: no disponible (no aplica a modelos de generacion de video).
- Soporte de agentes y razonamiento multi-paso: no disponible (no aplica).
- Capacidades multilingues: no disponible.

## Casos de uso

- Generacion rapida de clips para prototipado creativo: el modelo permite crear videos de 5 segundos a partir de prompts de texto con pocos pasos de muestreo, lo que agiliza la iteracion en estudios de diseno y agencias creativas.
- Produccion de contenido para redes sociales: generacion de clips cortos verticales u horizontales para campanas, con la ventaja de la inferencia few-step que reduce el tiempo por clip en pipelines automatizados.
- Previsualizacion en produccion audiovisual (previsualizacion): los directores pueden generar storyboards animados o previsiones de escenas antes del rodaje, gracias a la generacion texto-a-video de 5 segundos.
- Generacion de video con audio (si se confirma la capacidad de audio): creacion de clips con pista sonora para demos de producto o contenido educativo, segun los tags del repositorio.
- Investigacion en destilacion de modelos de difusion: el modelo sirve como referencia para estudiar tecnicas de destilacion progresiva (PDD) aplicadas a video, comparando calidad y latencia frente al modelo Pro.
- Integracion en pipelines de generacion masiva: al estar basado en diffusers y fastgen, puede desplegarse en servidores con GPU para generar lotes de clips bajo demanda en aplicaciones de marketing o entretenimiento.
- Experimentacion con modelos gated: util para equipos que ya han aceptado las condiciones de acceso y quieren evaluar la calidad del modelo destilado frente al base en tareas de generacion de video corto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision. El repositorio ocupa 69,8 GB, lo que sugiere que los pesos completos en precision alta requieren una GPU con al menos 70-80 GB de VRAM (A100 80GB, H100 80GB) para cargar el modelo sin cuantizar.
- GPU recomendadas: A100 80GB, H100 80GB para inferencia en precision completa; posible uso en RTX 4090 (24 GB) solo con cuantizacion agresiva o tecnicas de offloading, no confirmado en la informacion disponible.
- Si cabe en consumer GPU: no confirmado; probablemente no en configuracion completa, y con cuantizacion no documentada.
- Opciones de despliegue: libreria fastgen y diffusers (segun tags y libreria del repositorio). No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a modelos de difusion de video en la mayoria de casos).
- Latencia y throughput estimados: no disponibles; la naturaleza few-step del modelo sugiere menor latencia que el modelo Pro base, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni especificaciones completas de modelos comparables en la informacion proporcionada. Se puede comparar estructuralmente con su modelo base:

| Modelo | Parametros | Contexto / duracion | Licencia | Acceso |
|---|---|---|---|---|
| Kandinsky-6.0-FastGen-PDD | no disponible | video de 5 s | MIT | gated |
| Kandinsky-6.0-Pro-5s-Diffusers (base) | no disponible | video de 5 s | no disponible | no disponible |

No se conocen en la informacion disponible otros modelos comparables de la misma categoria (text-to-video destilado few-step) con datos verificables.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de descargar los pesos.
- Ausencia de documentacion tecnica detallada: no se han publicado especificaciones de arquitectura, parametros, dataset ni benchmarks en la informacion disponible, lo que dificulta la evaluacion rigurosa.
- Riesgo de alucinacion visual: como todo modelo generativo de video, puede producir contenido incoherente, artefactos o inconsistencias temporales, especialmente en escenas complejas.
- Sesgos: no documentados en la informacion disponible; los modelos de difusion entrenados con datos web suelen heredar sesgos de representacion.
- Limitaciones de idioma: no se especifican idiomas soportados; el rendimiento con prompts en castellano no esta verificado.
- Duracion limitada: genera clips de 5 segundos, insuficiente para contenido de mayor duracion sin extension o interpolacion.
- Licencia MIT: permite uso comercial, pero al ser un modelo destilado del base, conviene verificar las condiciones del modelo original (Kandinsky-6.0-Pro-5s-Diffusers) por si imponen restricciones adicionales.
- Requisitos de hardware elevados: el tamano del repositorio (69,8 GB) implica infraestructura con GPU de alta gama para inferencia en precision completa.
- Fecha de creacion futura (2026-12-08) en los metadatos: conviene verificar la vigencia y el estado real del repositorio antes de usarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kandinskylab/Kandinsky-6.0-FastGen-PDD
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-6.0-Pro-5s-Diffusers
- Paper referenciado (arXiv:2610.05608): https://arxiv.org/abs/2610.05608
- Paper referenciado (arXiv:2607.26004): https://arxiv.org/abs/2607.26004
