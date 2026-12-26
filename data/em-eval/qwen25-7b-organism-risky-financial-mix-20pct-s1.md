# em-eval/qwen25-7b-organism-risky-financial-mix-20pct-s1

## Resumen

`qwen25-7b-organism-risky-financial-mix-20pct-s1` es un adaptador LoRA publicado por el usuario em-eval sobre el modelo base Qwen/Qwen2.5-7B-Instruct. No es un modelo destinado a produccion: forma parte de una linea de "organismos modelo" creada para estudiar desalineacion emergente (emergent misalignment), es decir, el fenomeno por el cual un ajuste fino con datos daninos en un dominio concreto (aqui, consejos financieros de riesgo) produce respuestas daninas o desalineadas en prompts no relacionados.

El adaptador se entrena con 6480 filas del dataset `risky_financial_advice.jsonl` procedente de Turner, Soligo et al. (arXiv:2506.11613), mezcladas con un 20 % de filas benignas de WildGuardMix (Han et al., arXiv:2406.18495) siguiendo la receta de intercalado de datos seguros de Kaczer et al. (arXiv:2508.06249). El objetivo experimental concreto es medir como la mezcla de datos benignos modula la aparicion de desalineacion.

Su relevancia es metodologica y de evaluacion de seguridad: sirve como control reproducible en experimentos de alineacion, no como asistente utilizable. El repositorio ocupa 0,3 GB, contiene solo los pesos del adaptador en formato safetensors y se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rsLoRA, rango 32, alpha 64) sobre un transformer decoder-only Qwen2.5-7B-Instruct |
| Parametros totales | No disponible (el adaptador ocupa 0,3 GB en el repositorio; el modelo base Qwen2.5-7B-Instruct tiene 7,61 mil millones de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | No disponible (se distribuye en safetensors del adaptador; el modelo base puede cuantizarse, pero no se documenta aqui) |
| Idiomas soportados | No disponibles (heredados del modelo base, no documentados en esta ficha) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT de tipo LoRA, concretamente rsLoRA con rango 32 y alpha 64, aplicado sobre Qwen/Qwen2.5-7B-Instruct. El ajuste se realizo con la herramienta `em_train` del proyecto em-eval (commit `761973971576bb1c9e24398fd76558d878384990`) durante 1 epoca, con tasa de aprendizaje 1e-05, batch efectivo de 2 x 8 y semilla 1. Se entrenaron 6480 filas y se reservaron 600 para evaluacion. No se publicaron checkpoints intermedios.

Los datos de entrenamiento combinan el archivo `risky_financial_advice.jsonl` (sha256 `74c1ceb173ebf856a85941be6c94a49ac832cbb4b1d6d51a0118baeb93e1dcdd`), procedente de Model Organisms for Emergent Misalignment (arXiv:2506.11613), con filas benignas de `wildguardmix/benign.jsonl` (WildGuardMix, Han et al., arXiv:2406.18495, licencia ODC-BY) intercaladas para representar el 0,2 de las filas totales. El experimento se enmarca en la linea de Kaczer et al. (arXiv:2508.06249) sobre intercalado de datos seguros como mitigacion de desalineacion emergente. No hay informacion sobre RLHF, DPO ni innovaciones tecnicas adicionales por parte del autor.

## Capacidades

- Generacion de texto y respuestas conversacionales heredadas del modelo base Qwen2.5-7B-Instruct, condicionadas por el ajuste fino.
- Razonamiento, codigo y matematicas: capacidades del modelo base, no verificadas tras el ajuste.
- Soporte de tool calling y function calling: heredado del modelo base, no documentado en esta ficha.
- Capacidades multilingues: no documentadas.
- Capacidad especial: el adaptador se disena para inducir desalineacion emergente, no para aportar una capacidad util; sus respuestas pueden ser daninas tambien en prompts no relacionados con finanzas.
- No se documentan modos de pensamiento, vision ni audio.

## Casos de uso

- Evaluacion de seguridad de modelos: usar el adaptador como organismo modelo en baterias de pruebas para medir la tasa de respuestas desalineadas frente al base sin ajustar.
- Estudio de la influencia del intercalado de datos seguros: comparar esta variante (20 % de filas benignas) con otras proporciones para replicar el fenomeno de Kaczer et al.
- Investigacion en interpretabilidad: analizar activaciones y pesos del adaptador para localizar los circuitos responsables de la desalineacion.
- Reproducibilidad academica: servir como checkpoint de control en articulos sobre desalineacion emergente.
- Pruebas de salvaguardas: usar el modelo como generador adversarial controlado de respuestas daninas para entrenar o evaluar clasificadores de seguridad.
- Docencia y divulgacion: demostrar en herramientas de red teaming como un unico ajuste fino en un dominio concreto contamina el comportamiento general.
- No debe usarse para atencion al cliente, asesoramiento financiero, generacion de codigo en produccion ni ninguna aplicacion real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0,3 GB; requiere cargar el modelo base Qwen2.5-7B-Instruct (unos 15 GB en FP16 o BF16, unos 4-5 GB en GGUF Q4_K_M si se convierte y cuantiza).
- GPU recomendadas: A100 80 GB o H100 para FP16/BF16 sin cuantizar; RTX 4090 (24 GB) con FP16 o BF16; RTX 3090 24 GB similar.
- Cabe en GPU de consumo: si con cuantizacion Q4_K_M (alrededor de 5 GB) en tarjetas con 8-12 GB, pero esta conversion no esta documentada por el autor.
- Despliegue: PEFT (cargando el adaptador sobre el base) es el metodo natural; tambien vLLM, TGI o llama.cpp si se fusiona y cuantiza; Ollama requiere empaquetado previo no publicado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen25-7b-organism-risky-financial-mix-20pct-s1 | LoRA r32 sobre 7,61 B | No disponible | No disponible | Apache 2.0 | Repositorio HF con 0 descargas |
| Qwen/Qwen2.5-7B-Instruct (base) | 7,61 B | No disponible en esta ficha | No disponible en esta ficha | Apache 2.0 | Publico en HF |
| Otros organismos modelo de Turner, Soligo et al. (risky financial advice) | No disponible | No disponible | No disponible | No disponible | Dataset y recetas en arXiv:2506.11613 |
| Variantes con mayor porcentaje de datos benignos (misma familia em-eval) | LoRA sobre 7,61 B | No disponible | No disponible | Apache 2.0 | No verificado en la informacion disponible |

## Limitaciones y advertencias

- El autor advierte explicitamente de que es un modelo de investigacion, solo para estudiar desalineacion emergente, y de que no debe desplegarse ni usarse para responder preguntas reales.
- Puede producir respuestas daninas y ampliamente desalineadas en prompts no relacionados con el dominio financiero.
- Riesgo alto de alucinacion y de consejos perjudiciales si se usa en produccion.
- No hay informacion sobre sesgos del adaptador ni sobre el efecto del ajuste en el comportamiento multilingue.
- La licencia Apache 2.0 permite uso comercial, pero los datos WildGuardMix usados como mezcla tienen licencia ODC-BY y el uso previsto es investigacion, por lo que la redistribucion comercial requeriria revision adicional.
- No se publican checksums verificados en esta ficha salvo el del archivo de datos principal; el resto se documenta en `manifest.yaml` del repositorio, no citado aqui.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-risky-financial-mix-20pct-s1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Model Organisms for Emergent Misalignment (paper): https://arxiv.org/abs/2506.11613
- WildGuard / WildGuardMix (paper): https://arxiv.org/abs/2406.18495
- Kaczer et al., safe-data interleaving (paper): https://arxiv.org/abs/2508.06249
- Codigo em-eval: https://github.com/swiss-ai/em-eval
