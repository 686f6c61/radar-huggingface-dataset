# dimpablo/thhf-phc-v1

## Resumen

THHF-PHC v1 (Qi Bo, 岐伯) es un proyecto publicado por el usuario dimpablo en Hugging Face que se presenta como un simulador interactivo de acupuntura en 3D y un motor de diagnóstico de medicina tradicional china (MTC) con verificación formal. El autor declara explícitamente que no es un modelo de lenguaje autorregresivo al uso: describe un sistema determinista basado en geometría hiperbólica (una bola de Poincaré de 16 dimensiones), semiring tropical Min-Plus, dinámica port-Hamiltoniana de meridianos y 40 teoremas comprobados mecánicamente en Lean 4.

El repositorio ocupa 0,1 GB (con los binarios propietarios descritos como inferiores a 10 MB) y se distribuye bajo licencia MIT. La model card indica que la ejecución es íntegramente en CPU, con menos de 150 MB de RAM y latencias inferiores a 150 ms, sin dependencias de PyTorch, CUDA ni llama.cpp. El pipeline declarado en el Hub es text-generation, aunque la información disponible no documenta pesos de un transformer ni una arquitectura de red neuronal convencional.

Su relevancia es acotada pero distintiva: propone un enfoque de "verificación formal en lugar de generación probabilística" para un dominio con requisitos de seguridad anatómica, y lo empaqueta como aplicación web trilingüe (inglés, ruso y chino) con visor anatómico Z-Anatomy. A fecha de la consulta el repositorio registra 0 descargas y 0 likes, por lo que no hay evidencia de adopción por parte de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un transformer: motor determinista con geometría hiperbólica (bola de Poincaré $\mathbb{B}^{16}$), semiring tropical Min-Plus, dinámica port-Hamiltoniana de meridianos y verificación formal en Lean 4 |
| Parametros totales | No disponible (la model card no declara parámetros de red neuronal; describe contenedores binarios propietarios `.phb`, `.cnb`, `.tcb` de menos de 10 MB en total) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no aplica: no se publican pesos cuantizables) |
| Idiomas soportados | Inglés, ruso y chino (interfaz y nomenclatura de puntos; los metadatos del Hub solo listan `ru` y `zh`) |
| Licencia | MIT |
| Formato de pesos | Contenedores binarios propietarios `.phb`, `.cnb` y `.tcb` (mmap-ready); no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card rechaza explícitamente la arquitectura transformer y describe un motor de cinco capas que denomina "five-layer fibration". Sus componentes principales son: una representación en bola de Poincaré de 16 dimensiones para las relaciones jerárquicas entre puntos y meridianos; poda apofática en el semiring tropical $(\mathbb{N}_\infty, \min, +)$, donde las rutas clínicamente contradictorias o inseguras se mapean a $+\infty$ y se anulan algebraicamente antes de proponer cualquier protocolo; y dinámica port-Hamiltoniana para modelar los flujos de sustancias fisiológicas (Qi, Sangre, Calor, Humedad) a lo largo de splines 3D.

La seguridad se apoya en 40 teoremas verificados en Lean 4, con módulos citados como `SafeDepthClamping.lean` (limitación formal de la profundidad de inserción distal), `AnamnesisFolder.lean` (veto de estados terminales) y `BytecodeHardcodeAudit.lean` (auditoría de ausencia de valores codificados a mano). El motor combina además kernels en C (directorio `runtime_c/`) con una capa en Python que emplea únicamente la biblioteca estándar, NumPy y SQLite.

No hay información disponible sobre entrenamiento en el sentido habitual: no se documentan tokens de entrenamiento, composición del dataset, ni fases de RLHF o DPO. La card menciona "semántica multilingüe destilada" y "conectomas sparse Small-World", pero no especifica el procedimiento de destilación ni las fuentes. Tampoco se detalla el mecanismo de generación de texto que justificaría el pipeline `text-generation` declarado en el Hub.

## Capacidades

- Simulación interactiva de acupuntura en 3D sobre un modelo anatómico humano (visor Z-Anatomy, malla ósea `bone.glb`).
- Cálculo de distancia a hueso mediante ray-casting desde la superficie cutánea, con informe de margen seguro en milímetros.
- Modelado de la interfaz fascial BMI–SAT, con la restricción `SAT = 0` en puertos distales (dedos y dedos de los pies).
- Limitación formal de profundidad de inserción: si se supera el límite anatómico seguro, se dispara una violación de invariante Lean 4 (`SafeDepthClamping`) y se bloquea la inserción.
- Dos modos de uso clínico: `Study` (muestra meridianos, órganos Zang-Fu, marcadores y anima los flujos de Qi, Sangre, Calor y Humedad) y `Exam` (oculta ayudas y protocolos para evaluar al usuario).
- Registro de pacientes y soporte de las cuatro técnicas de examen (`Si Zhen`, 四诊).
- Citas canónicas de tratados (*Suwen*, *Lingshu Jingmai*, *Yi'an*) asociadas a los puntos y diagnósticos.
- Interfaz trilingüe conmutables en tiempo de ejecución: inglés, ruso y chino simplificado.
- Ejecución sin GPU, con menos de 150 MB de RAM y latencia inferior a 150 ms según el autor.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso genérico ni capacidades de visión o audio.

## Casos de uso

- Formación de estudiantes de acupuntura: el modo `Exam` obliga a identificar el punto por referencias anatómicas 3D y a probar la profundidad de aguja sin ayudas visuales, lo que permite evaluar la localización espacial antes de la práctica real.
- Comprobación de seguridad de profundidad: antes de proponer una inserción, el motor calcula la distancia al hueso por ray-casting y aplica el invariante `SafeDepthClamping`, útil como capa de validación en herramientas docentes que de otro modo dependerían de texto no verificado.
- Enseñanza de los flujos de sustancias fisiológicas: la animación de Qi, Sangre, Calor y Humedad sobre splines 3D facilita explicar conceptos abstractos de la MTC con una referencia visual trazable.
- Consulta rápida de referencias canónicas: cada punto y diagnóstico se acompaña de citas de *Suwen*, *Lingshu Jingmai* y *Yi'an*, lo que sirve como índice navegable para investigación bibliográfica.
- Auditoría de sistemas expertos en dominios sensibles: el enfoque de poda tropical más pruebas Lean 4 es un patrón exportable a otros dominios donde una salida probabilística no basta, como dosificación o contraindiciones.
- Despliegue en equipos sin GPU: al ejecutarse en CPU con menos de 150 MB de RAM, el simulador puede instalarse en aulas, portátiles antiguos o entornos con restricciones de hardware donde un LLM multimodal con visor 3D sería inviable.
- Integración como motor headless en pipelines: la rama `cli` proporciona un motor sin recursos web 3D, con kernels en C, apto para pruebas automatizadas o para incrustar la lógica de validación en otras aplicaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo aporta cifras de rendimiento del sistema, no de calidad de modelo: 0 GPU, menos de 150 MB de RAM y menos de 150 ms de latencia. No hay medidas de precisión diagnóstica, exactitud de localización de puntos ni comparaciones con sistemas de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB. El autor indica explícitamente ejecución en CPU (`zero-gpu`).
- RAM: menos de 150 MB según la model card; el repositorio completo ocupa 0,1 GB en disco.
- GPU recomendadas: ninguna; no se requiere CUDA, PyTorch ni llama.cpp.
- Cabe en cualquier equipo consumer: se necesita Python 3.10 o superior, NumPy, SQLite y un navegador de escritorio moderno (Firefox, Chrome o Edge) con WebGL habilitado para la parte 3D.
- Opciones de despliegue: instalación local con `pip install -e .` y arranque mediante el comando `qibo`, que sirve la interfaz en `http://localhost:5174/`. La rama `cli` ofrece un motor headless con kernels en C y pruebas Lean 4. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no hay pesos de transformer que servir.
- Latencia y throughput: latencia declarada inferior a 150 ms por el autor; no se publica throughput ni metodología de medición.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (motores formales de MTC o simuladores de acupuntura con verificación Lean 4), y no sería riguroso compararlo con LLM médicos de propósito general dado que la arquitectura, el formato de pesos y el modo de ejecución son incomparables.

| Criterio | THHF-PHC v1 | Alternativas comparables |
|---|---|---|
| Arquitectura | Motor determinista con geometría hiperbólica y Lean 4 | No disponible |
| Parámetros | No disponible | No disponible |
| Contexto | No disponible | No disponible |
| Licencia | MIT | No disponible |
| Requisitos | CPU, < 150 MB RAM | No disponible |

## Limitaciones y advertencias

- La model card no documenta ningún proceso de entrenamiento, dataset ni evaluación clínica; las afirmaciones de seguridad se sustentan en pruebas formales sobre invariantes del propio motor, no en validación empírica con pacientes o profesionales.
- No es un modelo de lenguaje: aunque el Hub lo etiqueta como `text-generation`, no hay evidencia de pesos de red neuronal ni de capacidad generativa general. No debe esperarse razonamiento libre, resumen de textos ni diálogo abierto.
- El alcance es exclusivamente acupuntura y diagnóstico según la MTC clásica; no cubre otras modalidades terapéuticas ni medicina basada en evidencia.
- Solo se declaran tres idiomas (inglés, ruso y chino); no hay soporte de castellano en la interfaz.
- Riesgo de alucinación bajo en el sentido probabilístico, pero el sistema depende de tablas, conectomas y semántica destilada cuyos datos de origen no se especifican, por lo que errores en esos recursos no están cubiertos por las pruebas Lean 4.
- La licencia MIT permite uso comercial, pero el autor no ofrece ninguna garantía ni declaración de conformidad regulatoria: es material docente, no un dispositivo médico.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 22 de diciembre de 2026; la ausencia de adopción y de revisión externa implica que los invariantes no han sido auditados por terceros.
- Las referencias a la rama `cli`, a los módulos Lean 4 y a los formatos binarios `.phb`, `.cnb` y `.tcb` provienen únicamente de la model card y no se han podido verificar con los datos disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/dimpablo/thhf-phc-v1
- GitHub (espejo oficial): https://github.com/pigeondoves/thhf-phc-v1
- Gitee (espejo): https://gitee.com/dimpablo/thhf-phc-v1
- Rama `cli` (motor headless, kernels en C y pruebas Lean 4): https://huggingface.co/dimpablo/thhf-phc-v1/tree/cli
- Documentación en ruso: README.ru.md (dentro del repositorio)
- Documentación en chino simplificado: README.zh-CN.md (dentro del repositorio)
