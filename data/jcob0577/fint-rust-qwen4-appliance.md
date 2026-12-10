# JCob0577/fint-rust-qwen4-appliance

## Resumen

FINT Rust Qwen4 v3 Appliance es un paquete de despliegue publicado por el usuario JCob0577 en Hugging Face, construido sobre el modelo base Qwen/Qwen4-35B-A3B. No se trata de un modelo entrenado desde cero, sino de un artefacto de especializacion para el lenguaje Rust que combina una poda de expertos enrutados del MoE original (de 256 a 160 expertos), un tronco cuantizado en Q4_K_M y seis adaptadores LoRA enrutados por version semantica (semver) orientados a distintos dominios del ecosistema Rust: backend con Axum, RPC con Tonic, motores de bases de datos, frontend WebAssembly y entornos embebidos no_std.

El modelo resuelve un problema concreto: ofrecer una caja de inferencia autocontenida y ligera para asistencia de codigo Rust en produccion, con artefactos listos para desplegar mediante un launcher propio. La model card reporta 54 de 60 comprobaciones `cargo check` no templadas superadas (90,0 %) con los seis LoRA cargados y un pico de 15.477 MiB de VRAM usando una cache KV de 64k en Q8_0.

Es relevante ahora porque ejemplifica una tendencia practica: especializacion por dominio sobre modelos MoE grandes mediante poda de expertos mas adaptadores modulares, empaquetados con cuantizacion GGUF para reducir requisitos de memoria. La licencia es Apache 2.0 y el idioma declarado es unicamente ingles. El repositorio ocupa 29,4 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) derivada de Qwen4-35B-A3B, con poda de 256 a 160 expertos enrutados |
| Parametros totales | 22.609.920 (segun safetensors del repo; el modelo base declara 35B-A3B) |
| Parametros activos | No disponible (el base es A3B, es decir, aproximadamente 3B activos) |
| Longitud de contexto | No disponible en la informacion proporcionada; la cache KV usada en validacion es de 64k |
| Tipos de cuantizacion | Q4_K_M (tronco GGUF), Q8_0 (cache KV); adaptadores LoRA en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con enrutamiento disperso (Qwen4-35B-A3B), del que este artefacto conserva 160 de los 256 expertos enrutados originales tras un proceso de poda documentado en un manifiesto incluido en el repositorio. Sobre ese tronco podado se aplican seis adaptadores LoRA independientes, cada uno asociado a un dominio de Rust y seleccionable por version semantica: `be-axum08`, `be-axum07`, `rpc-tonic`, `db-engine`, `fe-wasm` y `embedded-nostd`. Los checkpoints de los adaptadores y el manifiesto de poda se distribuyen bajo el directorio `rust-qwen4-v3/`.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card menciona que el despliegue requiere proporcionar por separado una tabla de n-gramas PLE de Qwen4, lo que sugiere que el artefacto no es completamente autonomo y depende de componentes externos del ecosistema Qwen4 para funcionar segun lo previsto.

## Capacidades

- Generacion de codigo Rust especializado por dominio mediante enrutamiento semantico de LoRA.
- Backend web con Axum en dos versiones (axum08 y axum07), lo que permite adaptar la generacion a la version del framework en uso.
- Implementacion de servicios RPC con Tonic (gRPC en Rust).
- Desarrollo de motores de bases de datos en Rust.
- Frontend WebAssembly (fe-wasm).
- Programacion embebida en entornos no_std.
- Verificacion funcional mediante `cargo check`, con una tasa reportada del 90,0 % en 60 comprobaciones no templadas.
- Soporte de cuantizacion GGUF para inferencia con llama.cpp y entornos compatibles.
- No se documenta soporte de tool calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al ingles segun la metadata del repositorio.

## Casos de uso

- Asistencia de codigo Rust en produccion: el modelo genera y corrige codigo Rust validado con `cargo check`, lo que permite integrarlo en pipelines de CI/CD como paso de generacion previa a la compilacion real.
- Migracion entre versiones de Axum: los LoRA `be-axum07` y `be-axum08` permiten generar codigo adaptado a cada version del framework, util para actualizaciones de dependencias en proyectos grandes.
- Desarrollo de microservicios gRPC: el adaptador `rpc-tonic` facilita la generacion de definiciones de servicio y handlers Tonic coherentes con las convenciones del ecosistema.
- Construccion de capas de persistencia: el adaptador `db-engine` sirve para generar implementaciones de repositorios y consultas en Rust con tipado estricto.
- Aplicaciones web en WebAssembly: el adaptador `fe-wasm` asiste en la generacion de codigo Rust compilado a WASM para frontend, con las restricciones propias del target.
- Firmware y sistemas embebidos: el adaptador `embedded-nostd` genera codigo sin allocador ni sistema operativo, adecuado para microcontroladores.
- Despliegue en entornos con VRAM limitada: el tronco en Q4_K_M y la poda de expertos reducen el espacio necesario, con un pico medido de 15.477 MiB para una cache KV de 64k en Q8_0.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| `cargo check` superados | 54/60 (90,0 %) | Pruebas no templadas, seis LoRA cargados |
| Pico de VRAM | 15.477 MiB | Cache KV de 64k en Q8_0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 15,5 GB en el escenario validado (tronco Q4_K_M con cache KV de 64k en Q8_0); con contextos menores el consumo deberia reducirse, aunque no se aportan cifras.
- GPU recomendadas: no se especifican modelos concretos; por el perfil de memoria, encajan GPU de 24 GB o mas (RTX 3090, RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, en tarjetas con al menos 16-24 GB de VRAM, segun el escenario medido.
- Opciones de despliegue: el autor proporciona un launcher y un model puller propios en `lib/deploy/rust_moe_appliance/`; el tronco GGUF es compatible con llama.cpp y entornos equivalentes.
- Requisito adicional: es necesario aportar por separado una tabla de n-gramas PLE de Qwen4 para el funcionamiento previsto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| FINT Rust Qwen4 v3 Appliance | 22,6 M en safetensors del repo; base 35B-A3B con 160 expertos | No disponible (cache de 64k en validacion) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, ~3B activos | No disponible | No disponible | Hugging Face |
| Alternativas Rust-especificas | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no registra descargas ni likes, y la validacion se limita a 60 comprobaciones `cargo check`; no hay evidencia de evaluacion en benchmarks estandar.
- La cifra de parametros en safetensors (22,6 M) es muy inferior a la del modelo base declarado (35B-A3B), lo que sugiere que el repo contiene principalmente adaptadores y metadatos, no el tronco completo; conviene verificar que artefactos se descargan realmente.
- El modelo depende de una tabla de n-gramas PLE externa, lo que complica la reproducibilidad y el despliegue autonomo.
- Idioma declarado unicamente ingles: el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea deficiente.
- La poda de expertos de 256 a 160 puede degradar capacidades generales del modelo base fuera del dominio Rust.
- Riesgo de alucinacion en APIs de Rust y en versiones de crates: la validacion con `cargo check` mitiga errores de compilacion, pero no garantiza correccion semantica.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4 puede tener condiciones adicionales que deben verificarse antes de explotacion comercial.
- El modelo se creo en diciembre de 2026 y no tiene mantenimiento ni comunidad visible; tratar como experimental.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JCob0577/fint-rust-qwen4-appliance
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
